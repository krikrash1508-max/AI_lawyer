"""Klauzula AI review engine (TO-BE process, docs/03_architecture.md):

mask identifiers → check against the playbook and Polish law references → report for the lawyer.
A new version from the counterparty is a new round: it is checked the same way and compared
with the previous round (what changed, which risks appeared or went away).
"""
import json
import time
from pathlib import Path

from . import compare, llm, masking, new_clause, observations, parser, rag, rounds, rules

PLAYBOOK_DIR = Path(__file__).resolve().parents[1] / "playbooks"


def load_playbook(playbook_id="nda_pl"):
    return json.loads((PLAYBOOK_DIR / (playbook_id + ".json")).read_text(encoding="utf-8"))


FILE_BREAK = "<<<KLAUZULA-FILE-BREAK>>>"


def mask_and_split(documents):
    """Mask a contract made of several files and split it into clauses (ADR-0013).

    documents: [{"filename", "text"}]; the first is the main contract, the rest are annexes.
    All files are masked together, so the same name gets the same placeholder everywhere.
    Annex n clauses get the ref prefix "A<n>": § 3 → "A1.3", text before the first heading → "A1".
    Every clause carries "file" — the name of its source file.
    """
    masked, counts = masking.mask(("\n\n" + FILE_BREAK + "\n\n").join(d["text"] for d in documents))
    parts = masked.split(FILE_BREAK)
    if len(parts) != len(documents):
        raise ValueError("Could not separate the uploaded files; upload them one by one.")
    clauses = []
    for i, (doc, part) in enumerate(zip(documents, parts)):
        for c in parser.split_clauses(part.strip("\n")):
            if i:
                c["ref"] = "A{}".format(i) if c["ref"] == "preamble" else "A{}.{}".format(i, c["ref"])
                if c["ref"] == "A{}".format(i):
                    c["heading"] = "Annex {}".format(i)
            c["file"] = doc.get("filename", "")
            clauses.append(c)
    return clauses, counts


def review(text, filename="", playbook_id="nda_pl", use_claude=None, previous=None, documents=None):
    """Check one version of a contract.

    documents: optional [{"filename", "text"}] — the main contract and its annexes (ADR-0013);
    when given, `text` is ignored.
    previous: optional {"round": 1, "clauses": [...], "findings": [...]} from the previous
    round (already masked). Then the result also says what changed since that round.
    It may also carry "decisions" (the lawyer's decisions of that round), "observations" and
    "rejected_history" — then the result says what happened to each edit we asked for (FR-027).
    """
    started = time.time()
    playbook = load_playbook(playbook_id)
    if documents:
        clauses, mask_counts = mask_and_split(documents)
        files = [d.get("filename", "") for d in documents]
    else:
        masked_text, mask_counts = masking.mask(text)
        clauses = parser.split_clauses(masked_text)
        files = [filename] if filename else []

    mode, note = "rules", ""
    if use_claude is None:
        use_claude = llm.available()
    findings = None
    model_obs = []
    if use_claude:
        try:
            findings = llm.check(clauses, playbook, observations=model_obs)
            mode = "claude"
        except Exception as exc:  # keep the demo usable if the API is unavailable
            note = "Claude mode failed ({}); used the rule-based check.".format(type(exc).__name__)
            model_obs = []
    if findings is None:
        findings = rules.check(clauses, playbook)
    # A new clause gets its number and a heading in the contract's style (FR-025).
    new_clause.annotate(findings, clauses, documents[0]["text"] if documents else text, playbook)

    # Polish law: every finding carries the legal basis of its playbook rule and 2–3 verbatim
    # excerpts from the source library found by BM25 search (ADR-0009) — never from the model.
    by_id = {r["id"]: r for r in playbook["rules"]}
    for f in findings:
        rule = by_id.get(f["rule_id"], {})
        f["legal_basis"] = rule.get("legal_basis", "")
        f["sources"] = rag.sources_for(rule) if rule else []

    counts = {lvl: sum(1 for f in findings if f["level"] == lvl) for lvl in ("risk", "review", "ok")}
    result = {
        "filename": filename,
        "files": files,
        "round": 1,
        "mode": mode,
        "note": note,
        "playbook": {k: playbook[k] for k in ("id", "title", "version", "status")},
        "masked": mask_counts,
        "clauses": clauses,
        "findings": findings,
        # prompt-v4: gaps and other points outside the playbook, for the lawyer (no level, no edit)
        "observations": observations.merge(observations.blanks(clauses), model_obs, findings),
        "counts": counts,
        "red_flags": counts["risk"],
        "seconds": round(time.time() - started, 2),
    }
    if previous:
        result["round"] = int(previous.get("round", 1)) + 1
        result.update(compare.compare(previous["clauses"], clauses, previous["findings"], findings))
        # FR-027: what happened to the edits we asked for; rejected edits and deleted clauses remembered.
        requested = rounds.requested_edits(previous, clauses, findings)
        history = rounds.rejected_history(previous)
        rounds.mark_findings(findings, history, requested)
        result["requested"] = requested
        result["rejected_history"] = history
        result["observations"] = rounds.drop_deleted_clause_notes(result["observations"], requested)
    return result
