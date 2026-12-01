// Klauzula AI v0.2 — front end (no framework). Follows the TO-BE process:
// upload → masked check against playbook + Polish law → report → lawyer decides → new version = next round.
const $ = (s, el = document) => el.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const LEVEL = { risk: "Red flag", review: "Review", ok: "OK" };

let current = null;      // review of the current round
let decisions = {};      // rule_id -> {decision, edit}
let verdict = "";        // "sign" | "edits" — the lawyer's decision for this round
let samples = null;
let notebookUrl = "";   // shared NotebookLM notebook (/api/status); empty → no NotebookLM buttons
let source = null;       // the files of the current round — sent again to build the contract with edits

async function api(path, body) {
  const res = await fetch(path, body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {});
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || "Server error " + res.status);
  return data;
}
async function getSamples() { return samples || (samples = await api("/api/samples")); }

// ---------- tabs ----------
document.querySelectorAll(".tabs button").forEach((b) => b.addEventListener("click", () => show(b.dataset.view)));
function show(view) {
  document.querySelectorAll(".tabs button").forEach((b) => b.setAttribute("aria-selected", b.dataset.view === view));
  document.querySelectorAll(".view").forEach((v) => (v.hidden = v.id !== "view-" + view));
  if (view === "playbook") loadPlaybook();
}

// ---------- review: a round ----------
// beforeRender: optional async step after the answer arrives (the progress ring finishes at 100%).
async function runReview(payload, nextRound = false, beforeRender = null) {
  $("#review-error").hidden = true;
  // FR-027: the previous round goes with the lawyer's decisions, so round N+1 remembers them (nothing stored on the server).
  if (nextRound && current) payload.previous = { round: current.round, clauses: current.clauses, findings: current.findings,
    observations: current.observations, decisions, rejected_history: current.rejected_history || {} };
  try {
    const result = await api("/api/review", payload);
    saveEta(result.mode, result.seconds);
    if (beforeRender) await beforeRender();
    current = result;
    source = payload.files ? { files: payload.files } : { text: payload.text, filename: payload.filename };
    decisions = {};
    // An edit rejected in an earlier round stays rejected until the lawyer accepts it (cross-testing #6).
    result.findings.forEach((f) => { if (f.rejected_in_round && f.suggested_edit) decisions[f.rule_id] = { decision: "rejected", edit: f.suggested_edit }; });
    verdict = "";
    renderReview();
    window.scrollTo({ top: 0, behavior: "smooth" });
    return true;
  } catch (e) {
    if (nextRound) { alert(e.message); return false; }
    $("#review-error").textContent = e.message;
    $("#review-error").hidden = false;
    return false;
  }
}

// ---------- progress estimate (the server reports no progress: one request) ----------
// Expected duration per mode, learned from the last runs (`seconds` in the answer); stored in this browser only.
let reviewMode = "rules";
const ETA_DEFAULT = { claude: 45, rules: 3 };
function loadEta(mode) {
  try { const v = +localStorage.getItem("klauzula.eta." + mode); if (v > 0) return v; } catch (e) { /* storage blocked */ }
  return ETA_DEFAULT[mode] || ETA_DEFAULT.rules;
}
function saveEta(mode, seconds) {
  if (!(seconds > 0) || !ETA_DEFAULT[mode]) return;
  try { localStorage.setItem("klauzula.eta." + mode, String(Math.round((loadEta(mode) + seconds) / 2 * 10) / 10)); } catch (e) { /* storage blocked */ }
}
// Fast at first, then slower; never above 95% until the answer arrives.
const estimate = (t, eta) => Math.min(95, Math.round(100 * (1 - Math.exp(-2 * t / eta))));
function stageLabel(t, eta, mode) {
  const f = t / eta;
  if (f < 0.15) return "Reading and masking names…";
  if (f < 0.85) return mode === "claude" ? "Claude is checking against the playbook…" : "Checking against the playbook…";
  return f < 1.5 ? "Preparing the report…" : "Taking longer than usual…";
}
const ring = (p) => `<svg viewBox="0 0 36 36" class="ring"><circle class="ring-bg" cx="18" cy="18" r="15.5" pathLength="100"/>` +
  `<circle class="ring-fg" cx="18" cy="18" r="15.5" pathLength="100" stroke-dashoffset="${100 - p}"/></svg><span class="pct">${p}%</span>`;

// ---------- upload: contract + annexes, status per file, explicit start (ADR-0013) ----------
const MAX_FILES = 10, MAX_TOTAL = 5 * 1024 * 1024, EXT = /\.(docx|txt|md)$/i;
const kb = (n) => (n < 1024 * 1024 ? `${Math.max(1, Math.round(n / 1024))} KB` : `${(n / 1024 / 1024).toFixed(1)} MB`);
const readB64 = (file) => new Promise((ok, fail) => {
  const r = new FileReader();
  r.onload = () => ok(r.result.split(",")[1] || "");
  r.onerror = () => fail(new Error("The file could not be read."));
  r.readAsDataURL(file);
});

function makeUploader({ list, row, start, hint, nextRound }) {
  let items = [];   // {id, name, size, status: checking|ok|error|analysing, clauses, error, b64}
  let busy = false, seq = 0;
  let progress = null;  // {p, label, startedAt, eta, mode, timer} while analysing
  const accepted = () => items.filter((i) => i.status === "ok" || i.status === "analysing");

  async function check(item, file) {
    try {
      item.b64 = await readB64(file);
      const res = await api("/api/parse", { file_b64: item.b64, filename: item.name });
      Object.assign(item, { status: "ok", clauses: res.clauses });
    } catch (e) {
      Object.assign(item, { status: "error", error: e.message, b64: null });
    }
    render();
  }

  function add(files) {
    if (busy) return;
    for (const file of files) {
      const item = { id: ++seq, name: file.name, size: file.size, status: "checking" };
      const used = items.filter((i) => i.status !== "error").reduce((s, i) => s + i.size, 0);
      if (!EXT.test(file.name)) Object.assign(item, { status: "error", error: "Only .docx, .txt or .md files." });
      else if (items.some((i) => i.status !== "error" && i.name === file.name && i.size === file.size)) Object.assign(item, { status: "error", error: "Already in the list." });
      else if (items.filter((i) => i.status !== "error").length >= MAX_FILES) Object.assign(item, { status: "error", error: `At most ${MAX_FILES} files.` });
      else if (used + file.size > MAX_TOTAL) Object.assign(item, { status: "error", error: "Over 5 MB in total." });
      items.push(item);
      if (item.status === "checking") check(item, file);
    }
    render();
  }

  function render() {
    list.hidden = row.hidden = !items.length;
    const ok = accepted();
    list.innerHTML = items.map((i) => {
      const n = ok.indexOf(i);
      const role = n === 0 ? "Main contract" : n > 0 ? `Annex ${n}` : "";
      const status = { checking: "Checking…", analysing: progress ? `${progress.label} · ${progress.secs} s` : "Analysing…", ok: `Uploaded · ${i.clauses} clause${i.clauses === 1 ? "" : "s"}`, error: `Error: ${esc(i.error)}` }[i.status];
      const icon = i.status === "analysing" && progress
        ? `<span class="u-icon" role="progressbar" aria-label="Analysis progress (estimate)" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${progress.p}">${ring(progress.p)}</span>`
        : `<span class="u-icon" aria-hidden="true">${{ checking: "", ok: "✓", error: "!" }[i.status] ?? ""}</span>`;
      return `<li class="upload ${i.status}" data-id="${i.id}">
        ${icon}
        <span class="u-name">${role ? `<span class="eyebrow">${role}</span>` : ""}<strong>${esc(i.name)}</strong> <span class="hint">${kb(i.size)}</span></span>
        <span class="u-status">${status}</span>
        <span class="u-actions">${!busy && n > 0 ? `<button class="btn small" data-main="${i.id}" title="Make this the main contract">Make main</button>` : ""}${busy ? "" : `<button class="btn small" data-remove="${i.id}" aria-label="Remove ${esc(i.name)}">✕</button>`}</span>
      </li>`;
    }).join("");
    const checking = items.some((i) => i.status === "checking");
    start.disabled = busy || checking || !ok.length;
    start.textContent = busy ? (progress ? `Analysing… ${progress.p}%` : "Analysing…") : "Start analysis";
    start.classList.toggle("busy", busy);
    start.style.setProperty("--p", (progress ? progress.p : 0) + "%");
    const errors = items.filter((i) => i.status === "error").length;
    hint.textContent = checking ? "Waiting for the files to be checked…"
      : !ok.length ? "No file uploaded yet."
      : `Will be analysed as one contract: main contract${ok.length > 1 ? ` + ${ok.length - 1} annex${ok.length > 2 ? "es" : ""}` : ""}.` + (errors ? ` ${errors} file${errors === 1 ? "" : "s"} with errors will be skipped.` : "");
  }

  list.addEventListener("click", (e) => {
    const rm = e.target.closest("[data-remove]"), mk = e.target.closest("[data-main]");
    if (rm) items = items.filter((i) => i.id !== +rm.dataset.remove);
    if (mk) { const i = items.find((x) => x.id === +mk.dataset.main); items = [i, ...items.filter((x) => x !== i)]; }
    render();
  });

  start.addEventListener("click", () => {
    const ok = accepted();
    if (start.disabled || !ok.length) return;
    analyse(ok, { files: ok.map((i) => ({ file_b64: i.b64, filename: i.name })) });
  });

  async function analyse(ok, payload) {
    busy = true;
    document.querySelectorAll(".sample-btn").forEach((b) => (b.disabled = true));
    ok.forEach((i) => (i.status = "analysing"));
    startProgress();
    const done = await runReview(payload, nextRound, finishProgress);
    stopProgress();
    busy = false;
    document.querySelectorAll(".sample-btn").forEach((b) => (b.disabled = false));
    if (done) items = [];
    else ok.forEach((i) => (i.status = "ok"));
    render();
  }

  // A built-in sample: shown as a file card with the same progress ring, analysed at once.
  function runText(name, text) {
    if (busy) return;
    const item = { id: ++seq, name, size: new Blob([text]).size, status: "ok", clauses: 0 };
    items = [item];
    analyse([item], { text, filename: name });
  }

  // Only the changing parts are repainted every tick, so the buttons and the list are not rebuilt.
  function paint() {
    const t = (Date.now() - progress.startedAt) / 1000;
    if (!progress.final) Object.assign(progress, { p: estimate(t, progress.eta), label: stageLabel(t, progress.eta, progress.mode) });
    progress.secs = Math.round(t);
    list.querySelectorAll(".upload.analysing").forEach((li) => {
      const icon = $(".u-icon", li);
      icon.setAttribute("aria-valuenow", progress.p);
      $(".ring-fg", icon).setAttribute("stroke-dashoffset", 100 - progress.p);
      $(".pct", icon).textContent = progress.p + "%";
      $(".u-status", li).textContent = `${progress.label} · ${progress.secs} s`;
    });
    start.textContent = `Analysing… ${progress.p}%`;
    start.style.setProperty("--p", progress.p + "%");
  }
  function startProgress() {
    progress = { p: 0, label: stageLabel(0, 1, reviewMode), secs: 0, startedAt: Date.now(), eta: loadEta(reviewMode), mode: reviewMode };
    render();
    progress.timer = setInterval(paint, 250);
  }
  function finishProgress() {
    clearInterval(progress.timer);
    Object.assign(progress, { p: 100, label: "Done", final: true });
    paint();
    list.querySelectorAll(".upload.analysing").forEach((li) => li.classList.add("done"));
    return new Promise((r) => setTimeout(r, 500));
  }
  function stopProgress() {
    if (progress) clearInterval(progress.timer);
    progress = null;
  }

  return { add, runText, reset: () => { if (!busy) { items = []; render(); } } };
}

const intakeUpload = makeUploader({ list: $("#uploads"), row: $("#start-row"), start: $("#start"), hint: $("#start-hint"), nextRound: false });
const nextUpload = makeUploader({ list: $("#next-uploads"), row: $("#next-start-row"), start: $("#next-start"), hint: $("#next-start-hint"), nextRound: true });

$("#sample-run").addEventListener("click", async () => {
  const s = await getSamples();
  intakeUpload.runText(sampleName(SAMPLE_ROUNDS[1]), s[SAMPLE_ROUNDS[1]]);
});
$("#paste-run").addEventListener("click", () => {
  const text = $("#paste").value.trim();
  if (text) runReview({ text, filename: "pasted text" });
});
$("#file-input").addEventListener("change", (e) => { intakeUpload.add([...e.target.files]); e.target.value = ""; });
const drop = $("#drop");
drop.addEventListener("dragover", (e) => { e.preventDefault(); drop.classList.add("over"); });
drop.addEventListener("dragleave", () => drop.classList.remove("over"));
drop.addEventListener("drop", (e) => { e.preventDefault(); drop.classList.remove("over"); intakeUpload.add([...e.dataTransfer.files]); });

$("#next-file").addEventListener("change", (e) => { nextUpload.add([...e.target.files]); e.target.value = ""; });
// The sample negotiation: version N is offered after round N-1 (round 1 → version 2, round 2 → version 3),
// and only while the negotiation is the sample one: after the lawyer's own contract the next sample is a
// different contract, so the round comparison would mark every clause as changed.
const SAMPLE_ROUNDS = { 1: "nda_counterparty_v1", 2: "nda_counterparty_v2", 3: "nda_counterparty_round3" };
const sampleName = (key) => `${key}.txt (sample)`;
function nextSampleKey(r) {
  if (!r || r.filename !== sampleName(SAMPLE_ROUNDS[r.round])) return null;
  return SAMPLE_ROUNDS[r.round + 1] || null;
}
$("#next-sample").addEventListener("click", async () => {
  const key = nextSampleKey(current);
  if (!key) return;
  const s = await getSamples();
  nextUpload.runText(sampleName(key), s[key]);
});

$("#new-review").addEventListener("click", () => {
  current = null;
  $("#workspace").hidden = true; $("#intake").hidden = false; $("#file-input").value = "";
  intakeUpload.reset(); nextUpload.reset();
});

function highlightPII(text) {
  return esc(text).replace(/\[(EMAIL|PHONE|KRS|NIP|PESEL|IBAN|NAME)_\d+\]/g, (m) => `<mark class="pii" title="Masked before analysis">${m}</mark>`);
}
const refLabel = (ref) => (ref === "preamble" || /^A\d+$/.test(ref) ? "" : `<span class="ref">§ ${esc(ref)}</span>`);
// Annex clauses have refs "A1", "A1.3" (ADR-0013): index of the source file, 0 = main contract.
const fileIndex = (ref) => +((/^A(\d+)(?:\.|$)/.exec(ref) || [])[1] || 0);

function renderReview() {
  const r = current;
  $("#intake").hidden = true;
  $("#workspace").hidden = false;
  $("#sum-file").textContent = `Round ${r.round} · ${r.filename || "contract"}`;
  $("#sum-chips").innerHTML = ["risk", "review", "ok"].map((l) => `<span class="chip ${l}">${r.counts[l]} ${LEVEL[l]}</span>`).join("");
  const masked = Object.entries(r.masked).map(([k, v]) => `${v} ${k}`).join(", ");
  $("#sum-meta").innerHTML = `Playbook: ${esc(r.playbook.title)} v${esc(r.playbook.version)} · ${r.mode === "claude" ? "Claude" : "rule-based check"} · ${r.seconds}s` +
    (masked ? `<br>Masked before analysis: ${esc(masked)}` : "") + (r.note ? `<br>${esc(r.note)}` : "");

  renderSince(r);
  renderDoc(r);

  const open = r.findings.filter((f) => f.level !== "ok");
  const ok = r.findings.filter((f) => f.level === "ok");
  $("#findings").innerHTML = (r.warning ? `<p class="warn-banner" role="alert">⚠ ${esc(r.warning)}</p>` : "") + observationsBlock(r.observations) + open.map(findingCard).join("") +
    (ok.length ? `<details class="ok-group"><summary>${ok.length} rules met the playbook</summary>${ok.map(findingCard).join("")}</details>` : "");
  bindFindings();
  bindObservations();
  renderDecision();
}

// prompt-v4: points outside the playbook (gaps left in the template, etc.) — no level; the lawyer can edit the text
// right in the card. Decisions are keyed "OBS-<n>" and go into the report like the findings' edits.
const obsKey = (i) => `OBS-${i + 1}`;
function observationsBlock(obs) {
  if (!obs || !obs.length) return "";
  return `<div class="obs">
    <div class="eyebrow">Observations outside the playbook · ${obs.length}</div>
    <p class="hint">Not checked against a rule — accept the text as it is (it stays in the contract, nothing is sent), edit it, or clear it to delete it.</p>
    <ul>${obs.map((o, i) => `<li data-obs="${obsKey(i)}" ${o.clause_ref ? `data-ref="${esc(o.clause_ref)}"` : ""}>
      <span class="meta" ${o.clause_ref ? 'tabindex="0" title="Show in the contract"' : ""}>${o.clause_ref ? `§ ${esc(o.clause_ref)}` : "whole contract"}</span>
      <p>${esc(o.note)}</p>
      <label class="std" for="edit-${obsKey(i)}">${o.quote ? "Contract text (editable)" : "Your wording (editable)"}</label>
      <textarea id="edit-${obsKey(i)}" rows="${Math.min(8, 2 + Math.ceil((o.quote || "").length / 90))}" placeholder="Type the wording to send…">${esc(o.quote || "")}</textarea>
      <div class="decide">
        <button class="btn" data-act="accepted">Accept as it is</button>
        <button class="btn" data-act="copy">Copy</button>
        <span class="decision"></span>
      </div></li>`).join("")}</ul></div>`;
}

function bindObservations() {
  document.querySelectorAll(".obs li[data-obs]").forEach((li) => {
    const key = li.dataset.obs, ta = li.querySelector("textarea"), meta = li.querySelector(".meta");
    if (li.dataset.ref) {
      meta.addEventListener("click", () => highlightClause(li.dataset.ref));
      meta.addEventListener("keydown", (e) => { if (e.key === "Enter") highlightClause(li.dataset.ref); });
      ta.addEventListener("focus", () => highlightClause(li.dataset.ref));
    }
    // "Accept" works with or without a change. Text accepted as it is = the lawyer agrees to keep it:
    // recorded in the report, nothing to send or to mark in the .docx (W9). An empty field = delete.
    const quote = (current.observations[+key.slice(4) - 1] || {}).quote || "";
    const norm = (s) => s.split(/\s+/).filter(Boolean).join(" ");
    const accept = li.querySelector('[data-act="accepted"]'), status = li.querySelector(".decision");
    const sync = () => {
      const on = decisions[key]?.decision === "accepted";
      const unchanged = norm(ta.value) === norm(quote), del = !norm(ta.value) && !!quote;
      accept.disabled = !on && !norm(ta.value) && !quote;  // nothing typed for a "whole contract" note
      accept.textContent = on ? "Undo" : del ? "Accept deletion" : unchanged ? "Accept as it is" : "Accept edit";
      status.textContent = on ? (del ? "Deletion accepted" : unchanged ? "Accepted as it is" : "Edit accepted") : "";
    };
    // A change after "Accept" keeps the accepted text in sync.
    ta.addEventListener("input", () => {
      if (decisions[key]) decisions[key].edit = ta.value;
      sync();
    });
    li.querySelectorAll("[data-act]").forEach((btn) => btn.addEventListener("click", async () => {
      if (btn.dataset.act === "copy") {
        try { await navigator.clipboard.writeText(ta.value); btn.textContent = "Copied"; } catch { ta.select(); }
        return;
      }
      const on = decisions[key]?.decision !== "accepted";
      if (on) decisions[key] = { decision: "accepted", edit: ta.value }; else delete decisions[key];
      li.classList.toggle("accepted", on);
      sync();
      renderDecision();
    }));
    sync();
  });
}

function highlightClause(ref) {
  document.querySelectorAll(".clause.active").forEach((c) => c.classList.remove("active"));
  const target = ref && document.getElementById("clause-" + ref);
  if (target) { target.classList.add("active"); target.scrollIntoView({ behavior: "smooth", block: "center" }); }
}

// What changed since the previous round (the counterparty's new version)
function renderSince(r) {
  const box = $("#since");
  if (!r.risk_changes) { box.hidden = true; return; }
  const changed = r.changes.filter((c) => c.status !== "unchanged").length;
  const rc = r.risk_changes.map((x) => `
    <div class="rc ${x.direction}"><strong>${x.direction === "new_risk" ? "New risk" : "Improved"}</strong>
      <span>${esc(x.topic)}${x.clause_ref ? ` (§ ${esc(x.clause_ref)})` : ""}: ${LEVEL[x.before]} → ${LEVEL[x.after]}. ${esc(x.explanation)}</span></div>`).join("");
  box.innerHTML = requestedBlock(r) + `<div class="eyebrow">Since round ${r.round - 1} · ${changed} of ${r.changes.length} clauses changed</div>` +
    (rc || '<p class="hint">No change in risk levels.</p>') +
    `<p class="hint">Tracked changes in a .docx are read as if accepted; changed clauses are marked in the text below.</p>`;
  box.hidden = false;
}

// FR-027: what the counterparty did with each edit we asked for in the previous round.
const REQ_STATUS = {
  accepted: ["Accepted", "ok"], changed_ok: ["Changed — meets the playbook", "ok"],
  changed: ["Changed — check", "review"], not_accepted: ["Not accepted", "risk"],
};
function requestedBlock(r) {
  if (!r.requested) return "";
  if (!r.requested.length) return `<div class="eyebrow">Our requested edits · round ${r.round - 1}</div><p class="hint">No edits were accepted in round ${r.round - 1}.</p>`;
  const rows = r.requested.map((x) => {
    const [label, cls] = REQ_STATUS[x.status] || [x.status, ""];
    const what = x.edit_type === "delete" ? "delete the clause" : x.edit_type === "add_clause" ? "add a clause" : "amend";
    return `<li class="req ${cls}"><span class="chip ${cls}">${label}</span> <strong>${esc(x.topic)}</strong>` +
      `${x.clause_ref ? ` (§ ${esc(x.clause_ref)})` : ""} — we asked to ${what}` +
      `${x.level_now && x.status !== "accepted" ? ` · now ${LEVEL[x.level_now]}` : ""}</li>`;
  }).join("");
  const done = r.requested.filter((x) => x.status === "accepted" || x.status === "changed_ok").length;
  return `<div class="eyebrow">Our requested edits · round ${r.round - 1} · ${done} of ${r.requested.length} settled</div><ul class="requested">${rows}</ul>`;
}

function renderDoc(r) {
  const worst = {};
  r.findings.forEach((f) => {
    if (!f.clause_ref || f.level === "ok") return;
    if (worst[f.clause_ref] !== "risk") worst[f.clause_ref] = f.level;
  });
  const diffHtml = (d) => d.map(([op, t]) => op === "+" ? `<ins>${highlightPII(t)}</ins>` : op === "-" ? `<del>${highlightPII(t)}</del>` : highlightPII(t)).join("");
  const items = r.changes || r.clauses.map((c) => ({ ref: c.ref, heading: c.heading, status: "unchanged", diff: [["=", c.text]] }));
  const files = r.files || [];
  let shown = -1;
  const fileBreak = (ref) => {
    const i = fileIndex(ref);
    if (files.length < 2 || i === shown) return "";
    shown = i;
    return `<div class="file-break eyebrow">${i ? `Annex ${i}` : "Main contract"} · ${esc(files[i] || "")}</div>`;
  };
  $("#doc").innerHTML = items.map((c) => `${fileBreak(c.ref)}
    <section class="clause ${c.status === "removed" ? "removed" : worst[c.ref] || ""}" ${c.status === "removed" ? "" : `id="clause-${esc(c.ref)}"`}>
      <h3>${refLabel(c.ref)}${esc(c.heading)}${c.status !== "unchanged" ? `<span class="tag">${c.status}</span>` : ""}</h3>
      <p>${diffHtml(c.diff)}</p>
    </section>`).join("");
}

// Legal sources: verbatim excerpts from docs/rag/sources/ found by BM25 search (ADR-0009)
function sourcesBlock(sources) {
  if (!sources || !sources.length) return "";
  const items = sources.map((s) => `
    <li>
      <div class="src-name">${s.url ? `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.source)}</a>` : esc(s.source)}</div>
      <div class="src-section">${esc(s.section)}</div>
      <blockquote>${esc(s.text)}</blockquote>
    </li>`).join("");
  return `<details class="sources"><summary>Legal sources · ${sources.length}</summary>
    <p class="hint">Quoted word for word from the Klauzula AI source library (same files as the NotebookLM notebook). Excerpts are to verify against the official text.</p>
    <ul>${items}</ul></details>`;
}

// prompt-v3: Claude drafts over the counterparty's text; the rule-based mode shows the playbook clause.
const EDIT_LABEL = { fill_blank: "Fill in the blank", amend: "Amend the counterparty's text", add_clause: "Add a clause", delete: "Delete the clause" };
const editLabel = (f) => f.edit_source === "model" && EDIT_LABEL[f.edit_type]
  ? `${EDIT_LABEL[f.edit_type]} · drafted by Claude` : f.edit_type === "add_clause" ? "Add a clause · playbook wording" : "Playbook wording";
// Cross-testing #4: why Claude's wording differs from the Playbook tab.
const editHint = (f) => f.edit_source === "model"
  ? '<p class="hint">Drafted over the counterparty\'s own text to reach the playbook position — the wording on the Playbook tab is a reference, not the text to paste.</p>' : "";
// FR-027: decisions from earlier rounds, shown on the card.
function historyNote(f) {
  if (f.rejected_in_round) return `<p class="history">You rejected this edit in round ${esc(f.rejected_in_round)} — it stays rejected unless you accept it.</p>`;
  if (f.requested_in_round) return `<p class="history">We asked for this in round ${esc(f.requested_in_round)}: ${f.requested_status === "changed" ? "the counterparty changed the clause, but not enough" : "the counterparty did not accept it"}.` +
    `${f.requested_edit && f.requested_edit !== f.suggested_edit ? `<br><span class="eyebrow">Our wording in round ${esc(f.requested_in_round)}</span> ${esc(f.requested_edit)}` : ""}</p>`;
  return "";
}

function findingCard(f) {
  const where = f.clause_ref ? `§ ${esc(f.clause_ref)}` : "missing";
  return `
  <div class="finding ${f.level} ${f.suggested_edit ? decisions[f.rule_id]?.decision || "" : ""}" data-rule="${esc(f.rule_id)}" data-ref="${esc(f.clause_ref || "")}">
    <header><h4>${esc(f.topic)}</h4><span class="meta">${esc(f.rule_id)} · ${where} · ${LEVEL[f.level]}</span></header>
    ${f.quote ? `<blockquote>${highlightPII(f.quote)}</blockquote>` : ""}
    <p class="why">${esc(f.explanation)}</p>
    <p class="std">Playbook: ${esc(f.standard)}</p>
    ${f.legal_basis ? `<p class="law"><span class="eyebrow">Polish law · to verify</span> ${esc(f.legal_basis)}</p>` : ""}
    ${sourcesBlock(f.sources)}
    ${f.suggested_edit ? `
      ${historyNote(f)}
      <label class="std" for="edit-${esc(f.rule_id)}">${editLabel(f)} (editable)</label>
      ${editHint(f)}
      ${f.edit_warning ? `<p class="edit-warning">⚠ ${esc(f.edit_warning)}</p>` : ""}
      <textarea id="edit-${esc(f.rule_id)}" rows="${Math.min(8, 2 + Math.ceil(f.suggested_edit.length / 90))}">${esc(f.suggested_edit)}</textarea>
      ${f.note_for_counterparty ? `<p class="note-cp"><span class="eyebrow">Note for the counterparty</span> ${esc(f.note_for_counterparty)}</p>` : ""}
      <div class="decide">
        <button class="btn" data-act="accepted">Accept edit</button>
        <button class="btn" data-act="rejected">Reject</button>
        <button class="btn" data-act="copy">Copy</button>
        ${askButton(f)}
        <span class="decision">${decisions[f.rule_id]?.decision === "rejected" ? "Rejected" : ""}</span>
      </div>` : askButton(f) ? `<div class="decide">${askButton(f)}<span class="decision"></span></div>` : ""}
  </div>`;
}

// ---------- NotebookLM: follow-up questions on a Red flag / Review ----------
// NotebookLM cannot take a question in the link, so the button copies a ready question and opens the notebook.
// No contract text goes to NotebookLM (Google) — only the rule, level, clause number and playbook position
// (05_legal_compliance: never a contract or a party's name; masking does not hide company names).
function askButton(f) {
  if (!notebookUrl || (f.level !== "risk" && f.level !== "review")) return "";
  return `<a class="btn ask-nb" href="${esc(notebookUrl)}" target="_blank" rel="noopener" data-ask="${esc(f.rule_id)}"
    title="Copies a question about this finding and opens the shared NotebookLM notebook — paste it there (⌘V / Ctrl+V)">Ask NotebookLM ↗</a>`;
}
function notebookQuestion(f) {
  const where = f.clause_ref ? `in clause § ${f.clause_ref} of a mutual NDA` : "because a mutual NDA has no such clause";
  return `${f.rule_id} ${f.topic} — Klauzula AI rated this ${LEVEL[f.level]} ${where}. Our playbook: ${f.standard} ` +
    `Explain why this is a ${f.level === "review" ? "point to review" : "risk"} ` +
    `under Polish and EU law, cite the sources, and suggest wording that matches our playbook.`;
}

function bindFindings() {
  document.querySelectorAll(".finding").forEach((card) => {
    const rule = card.dataset.rule;
    card.querySelector("header").addEventListener("click", () => highlightClause(card.dataset.ref));
    const ask = card.querySelector("[data-ask]");
    if (ask) ask.addEventListener("click", async () => {   // the link itself opens the notebook in a new tab
      const f = current.findings.find((x) => x.rule_id === rule);
      const msg = card.querySelector(".decision");
      try {
        await navigator.clipboard.writeText(notebookQuestion(f));
        msg.textContent = "Question copied — paste it into NotebookLM (⌘V / Ctrl+V)";
      } catch {
        msg.textContent = "NotebookLM opened — the question could not be copied, type it there.";
      }
    });
    card.querySelectorAll("[data-act]").forEach((btn) => btn.addEventListener("click", async () => {
      const ta = card.querySelector("textarea");
      if (btn.dataset.act === "copy") {
        try { await navigator.clipboard.writeText(ta.value); btn.textContent = "Copied"; } catch { ta.select(); }
        return;
      }
      decisions[rule] = { decision: btn.dataset.act, edit: ta.value };
      card.classList.remove("accepted", "rejected");
      card.classList.add(btn.dataset.act);
      card.querySelector(".decision").textContent = btn.dataset.act === "accepted" ? "Edit accepted" : "Rejected";
      renderDecision();
    }));
  });
}

// ---------- the lawyer's decision: any red flags? ----------
function renderDecision() {
  const r = current;
  const accepted = Object.values(decisions).filter((d) => d.decision === "accepted").length;
  const openRisk = r.findings.filter((f) => f.level === "risk" && decisions[f.rule_id]?.decision !== "accepted").length;
  $("#dp-question").textContent = r.red_flags ? `Any red flags? Klauzula AI found ${r.red_flags}.` : "Any red flags? Klauzula AI found none.";
  $("#dp-hint").textContent = `${accepted} edit${accepted === 1 ? "" : "s"} accepted` + (openRisk ? ` · ${openRisk} red flag${openRisk === 1 ? "" : "s"} without an accepted edit` : "") + ". You decide.";
  document.querySelectorAll(".verdict").forEach((b) => b.classList.toggle("primary", b.dataset.verdict === verdict));
  $("#dp-out").hidden = !verdict;
  $("#contract-hint").textContent = `Contract with ${accepted} accepted edit${accepted === 1 ? "" : "s"}:`;
  $("#next-round").hidden = verdict !== "edits";
  const nextVersion = r.round + 1;
  $("#next-sample").textContent = `Try sample version ${nextVersion}`;
  $("#next-sample").hidden = !nextSampleKey(r);
  if (verdict === "sign") {
    $("#dp-result").innerHTML = "<strong>Ready for signing.</strong> " +
      (openRisk ? `Note: ${openRisk} red flag${openRisk === 1 ? " stays" : "s stay"} in the text — the report records that you accepted the risk.` : "The report records your decision for sales.");
  } else if (verdict === "edits") {
    $("#dp-result").innerHTML = accepted
      ? `<strong>${accepted} edit${accepted === 1 ? "" : "s"} for the counterparty.</strong> Export the report; sales / purchasing sends the edits.`
      : "<strong>No edits accepted yet.</strong> Accept the edits you want to send in the cards below, then export.";
    $("#dp-result").innerHTML += ' <span class="hint">Klauzula AI does not send anything: download the report or the .docx below and send it yourself.</span>';
  }
}
document.querySelectorAll(".verdict").forEach((b) => b.addEventListener("click", () => { verdict = b.dataset.verdict; renderDecision(); }));

document.querySelectorAll("[data-export]").forEach((b) => b.addEventListener("click", () => {
  download("/api/export", { review: current, decisions, verdict, format: b.dataset.export });
}));

// Download a file by a plain form post: the server answers "attachment" and the browser saves the file
// itself. A file built in the page (blob link) is not saved by Safari on iPhone.
function download(path, data) {
  const form = Object.assign(document.createElement("form"), { method: "POST", action: path, enctype: "text/plain" });
  form.hidden = true;
  const field = Object.assign(document.createElement("textarea"), { name: "payload", value: JSON.stringify(data) });
  form.appendChild(field);
  document.body.appendChild(form);
  form.submit();
  form.remove();
}

// The contract with the accepted edits as a .docx with Word track changes (author "Alpha Logistics"),
// placed on the original text (real names, not placeholders); an uploaded .docx keeps its formatting.
// First a check (errors, edits not placed), then the download itself by a form post.
document.querySelectorAll("[data-contract]").forEach((b) => b.addEventListener("click", async () => {
  const data = { ...source, review: current, decisions, style: b.dataset.contract };
  const res = await fetch("/api/contract", { method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data) });
  if (!res.ok) { alert((await res.json().catch(() => ({}))).error || "Server error " + res.status); return; }
  const notPlaced = JSON.parse(res.headers.get("X-Not-Placed") || "[]");
  const note = $("#contract-note");
  note.textContent = notPlaced.length ? `Not placed automatically — add by hand in Word: ${notPlaced.join("; ")}.` : "";
  note.hidden = !notPlaced.length;
  download("/api/contract", data);
}));

// ---------- playbook ----------
async function loadPlaybook() {
  const pb = await api("/api/playbook");
  $("#pb-title").textContent = `${pb.title} · v${pb.version}`;
  $("#pb-status").textContent = `Status: ${pb.status}. ${pb.legal_basis_status || ""}`;
  $("#pb-table").innerHTML = "<tr><th>Rule</th><th>Topic</th><th>Standard position</th><th>Red flag</th><th>Polish law</th><th>Fallback wording</th></tr>" +
    pb.rules.map((r) => `<tr><td>${esc(r.id)}</td><td>${esc(r.topic)}</td><td>${esc(r.standard)}</td><td>${esc(r.red_flag)}</td><td class="law">${esc(r.legal_basis)}</td><td class="edit">${esc(r.suggested_edit)}</td></tr>`).join("");
}

api("/api/status").then((s) => {
  reviewMode = s.claude_available ? "claude" : "rules";
  notebookUrl = s.notebooklm_url || "";
  document.querySelectorAll(".nb-open").forEach((a) => { a.href = notebookUrl; a.hidden = !notebookUrl; });
  $("#mode-badge").textContent = s.claude_available ? `Claude mode · ${s.model}` : "Demo mode · rule-based";
}).catch(() => ($("#mode-badge").textContent = "Server offline"));
