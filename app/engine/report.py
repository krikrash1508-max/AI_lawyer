"""Export a review with the lawyer's decisions as a Word-compatible file or Markdown."""
import html
from datetime import date

LEVEL_LABEL = {"risk": "Red flag", "review": "Review", "ok": "OK"}
EDIT_LABEL = {"fill_blank": "Fill in the blank", "amend": "Amended wording", "add_clause": "New clause",
              "delete": "Delete the clause"}
DECISION_LABEL = {"accepted": "Edit accepted", "rejected": "Edit rejected", "": "No decision"}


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
    if review.get("risk_changes"):
        lines += ["## Since the previous round", ""]
        for x in review["risk_changes"]:
            lines.append("- {}: {} — {} → {}".format(
                "New risk" if x["direction"] == "new_risk" else "Improved", x["topic"],
                LEVEL_LABEL[x["before"]], LEVEL_LABEL[x["after"]]))
        lines.append("")
    if verdict == "edits" and (accepted or accepted_obs):
        lines += ["## Edits to send to the counterparty", ""]
        # Two rules on one sentence may carry one combined edit (prompt-v4.3): it is listed once.
        sent = {}
        for f in accepted:
            where = "§ " + f["clause_ref"] if f.get("clause_ref") else "new clause"
            text = decisions[f["rule_id"]].get("edit") or f["suggested_edit"]
            key = (where, " ".join(text.split()))
            if key in sent:
                lines[sent[key]] = lines[sent[key]].replace(" (" + where + "):", " / {} ({}):".format(f["topic"], where), 1)
                continue
            sent[key] = len(lines)
            lines += ["- {} ({}): {}".format(f["topic"], where, text)]
            if f.get("note_for_counterparty"):
                lines += ["  Why: " + f["note_for_counterparty"]]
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
