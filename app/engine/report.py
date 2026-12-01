"""Export a review with the lawyer's decisions as a Word-compatible file or Markdown."""
import html
from datetime import date

LEVEL_LABEL = {"risk": "Red flag", "review": "Review", "ok": "OK"}
EDIT_LABEL = {"fill_blank": "Fill in the blank", "amend": "Amended wording", "add_clause": "New clause",
              "delete": "Delete the clause"}
DECISION_LABEL = {"accepted": "Edit accepted", "rejected": "Edit rejected", "": "No decision"}


def _norm(text):
    return " ".join((text or "").split())


def absorbed_edits(items):
    """{id: id_of_the_edit_that_contains_it} for edits of one sentence (same clause and quote) where one
    edit's text is inside another's — e.g. NDA-06 "penalty PLN 50,000" and NDA-07 "penalty PLN 50,000.
    Each Party shall otherwise be liable…" (security test W8). The longer edit is applied once.
    items: [(id, clause_ref, quote, text)]."""
    out = {}
    for i, ref, quote, text in items:
        for j, ref2, quote2, text2 in items:
            if (i != j and ref and ref == ref2 and _norm(quote) and _norm(quote) == _norm(quote2)
                    and _norm(text) and _norm(text) != _norm(text2) and _norm(text) in _norm(text2)):
                out[i] = j
                break
    return out


def observation_edit(o, d):
    """What an accepted observation changes: None — nothing (not accepted, or the text was left as it
    was), "" — the quoted text is deleted (the lawyer cleared the field), else the new wording."""
    if not d or d.get("decision") != "accepted":
        return None
    edit, quote = (d.get("edit") or "").strip(), (o.get("quote") or "").strip()
    if not edit:
        return "" if quote else None
    return None if " ".join(edit.split()) == " ".join(quote.split()) else edit


VERDICT_LABEL = {
    "sign": "Ready for signing — no edits to send",
    "edits": "Edits to send to the counterparty (via sales / purchasing)",
    "": "Not decided yet",
}


def to_markdown(review, decisions, verdict=""):
    accepted = [f for f in review["findings"]
                if f["level"] != "ok" and decisions.get(f["rule_id"], {}).get("decision") == "accepted"]
    # Observations the lawyer edited in place are keyed "OBS-<n>" (1-based, in the order shown).
    obs_edits = [(o, "OBS-{}".format(i)) for i, o in enumerate(review.get("observations") or [], 1)]
    # An observation accepted with its text unchanged is not an edit (it never goes to the counterparty).
    accepted_obs = [(o, k, observation_edit(o, decisions.get(k))) for o, k in obs_edits]
    accepted_obs = [x for x in accepted_obs if x[2] is not None]
    lines = [
        "# Contract review report — {}".format(review.get("filename") or "contract"),
        "",
        "Date: {} · Round {} · Playbook: {} v{} · Mode: {}".format(
            date.today().isoformat(), review.get("round", 1), review["playbook"]["title"],
            review["playbook"]["version"], review["mode"]),
        "",
        "> Prepared with Klauzula AI as a working aid for the lawyer. It is not legal advice; "
        "the lawyer reviews and decides on every point.",
        "",
        "Lawyer's decision: {}".format(VERDICT_LABEL.get(verdict, VERDICT_LABEL[""])),
        "",
    ]
    if review.get("warning"):
        lines += ["**Warning:** " + review["warning"], ""]
    lines += [
        "Red flags: {} · Review: {} · OK: {}".format(
            review["counts"]["risk"], review["counts"]["review"], review["counts"]["ok"]),
        "",
    ]
    if review.get("observations"):
        lines += ["## Observations outside the playbook (for the lawyer)", ""]
        for o, key in obs_edits:
            where = "§ " + o["clause_ref"] if o.get("clause_ref") else "whole contract"
            lines.append("- {}: {}{}".format(where, o["note"], ' — "{}"'.format(o["quote"]) if o.get("quote") else ""))
            new = observation_edit(o, decisions.get(key))
            if new == "":
                lines.append("  Lawyer's decision: delete this text")
            elif new:
                lines.append("  Lawyer's wording: {}".format(new))
            elif decisions.get(key, {}).get("decision") == "accepted":
                lines.append("  Lawyer's decision: accepted as it is (no change to send)")
        lines.append("")
    if review.get("requested"):
        # FR-027: what the counterparty did with each edit we asked for in the previous round.
        label = {"accepted": "Accepted", "changed_ok": "Changed — meets the playbook",
                 "changed": "Changed — check", "not_accepted": "Not accepted"}
        lines += ["## Our requested edits (round {})".format(review["round"] - 1), ""]
        for x in review["requested"]:
            lines.append("- {}{}: {}".format(x["topic"], " (§ {})".format(x["clause_ref"]) if x.get("clause_ref") else "",
                                             label.get(x["status"], x["status"])))
        lines.append("")
    if review.get("risk_changes"):
        lines += ["## Since the previous round", ""]
        for x in review["risk_changes"]:
            lines.append("- {}: {} — {} → {}".format(
                "New risk" if x["direction"] == "new_risk" else "Improved", x["topic"],
                LEVEL_LABEL[x["before"]], LEVEL_LABEL[x["after"]]))
        lines.append("")
    if verdict == "edits" and (accepted or accepted_obs):
        lines += ["## Edits to send to the counterparty", ""]
        # Two rules on one sentence (prompt-v4.3, W8): an identical edit, or one inside the other, is listed
        # once — the fuller wording, under both topics ("Contractual penalty / Liability and indemnities").
        text_of = {f["rule_id"]: decisions[f["rule_id"]].get("edit") or f["suggested_edit"] for f in accepted}
        into = absorbed_edits([(f["rule_id"], f.get("clause_ref"), f.get("quote"), text_of[f["rule_id"]])
                               for f in accepted])
        groups, order = {}, []
        for f in accepted:
            where = "§ " + f["clause_ref"] if f.get("clause_ref") else "new clause"
            target = next(g for g in accepted if g["rule_id"] == into.get(f["rule_id"], f["rule_id"]))
            key = (where, _norm(text_of[target["rule_id"]]))
            if key not in groups:
                groups[key] = {"topics": [], "f": target, "where": where}
                order.append(key)
            groups[key]["topics"].append(f["topic"])
        for key in order:
            g = groups[key]
            lines += ["- {} ({}): {}".format(" / ".join(g["topics"]), g["where"], text_of[g["f"]["rule_id"]])]
            if g["f"].get("note_for_counterparty"):
                lines += ["  Why: " + g["f"]["note_for_counterparty"]]
        for o, k, new in accepted_obs:
            where = "§ " + o["clause_ref"] if o.get("clause_ref") else "whole contract"
            lines += ["- Outside the playbook ({}): {}".format(
                where, new or 'delete "{}"'.format(o.get("quote", "").strip()))]
        lines.append("")
    lines += [
        "| # | Topic | Result | Clause | Decision |",
        "|---|---|---|---|---|",
    ]
    for i, f in enumerate(review["findings"], 1):
        lines.append("| {} | {} | {} | {} | {} |".format(
            i, f["topic"], LEVEL_LABEL[f["level"]], "§ " + f["clause_ref"] if f.get("clause_ref") else "missing",
            DECISION_LABEL[decisions.get(f["rule_id"], {}).get("decision", "")]))
    lines.append("")
    for f in review["findings"]:
        if f["level"] == "ok":
            continue
        d = decisions.get(f["rule_id"], {})
        lines += ["## {} — {} ({})".format(f["rule_id"], f["topic"], LEVEL_LABEL[f["level"]]), ""]
        if f.get("quote"):
            lines += ["Contract text: \"{}\"".format(f["quote"]), ""]
        lines += ["Why: " + f["explanation"], "", "Playbook standard: " + f["standard"], ""]
        if f.get("legal_basis"):
            lines += ["Polish law (to verify): " + f["legal_basis"], ""]
        if f.get("sources"):
            lines += ["Legal sources (Klauzula AI source library, to verify):", ""]
            lines += ["- {} — {}".format(x["source"], x["section"]) for x in f["sources"]]
            lines.append("")
        if f.get("suggested_edit"):
            lines += ["{}: {}".format(EDIT_LABEL.get(f.get("edit_type"), "Suggested wording")
                                      if f.get("edit_source") == "model" else "Playbook wording",
                                      d.get("edit") or f["suggested_edit"]), ""]
            if f.get("edit_warning"):
                lines += ["Check: " + f["edit_warning"], ""]
            if f.get("note_for_counterparty"):
                lines += ["Note for the counterparty: " + f["note_for_counterparty"], ""]
        if d.get("comment"):
            lines += ["Lawyer's comment: " + d["comment"], ""]
    return "\n".join(lines)


def to_word_html(review, decisions, verdict=""):
    """HTML that Word opens as a document (saved with a .doc extension)."""
    md = to_markdown(review, decisions, verdict)
    body = []
    for line in md.split("\n"):
        esc = html.escape(line)
        if line.startswith("# "):
            body.append("<h1>{}</h1>".format(esc[2:]))
        elif line.startswith("## "):
            body.append("<h2>{}</h2>".format(esc[3:]))
        elif line.startswith("> "):
            body.append("<p><i>{}</i></p>".format(esc[5:]))
        elif line.startswith("- "):
            body.append("<p>• {}</p>".format(esc[2:]))
        elif line.startswith("|---"):
            continue
        elif line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            body.append("<tr>" + "".join("<td>{}</td>".format(html.escape(c)) for c in cells) + "</tr>")
        elif line:
            body.append("<p>{}</p>".format(esc))
    out, in_table = [], False
    for b in body:
        if b.startswith("<tr>") and not in_table:
            out.append('<table border="1" cellpadding="4" style="border-collapse:collapse">')
            in_table = True
        if not b.startswith("<tr>") and in_table:
            out.append("</table>")
            in_table = False
        out.append(b)
    if in_table:
        out.append("</table>")
    return ("<html><head><meta charset='utf-8'><style>body{font-family:Calibri,Arial,sans-serif;font-size:11pt}"
            "h1{font-size:16pt}h2{font-size:13pt}</style></head><body>" + "\n".join(out) + "</body></html>")
