"""Memory between rounds (FR-027, cross-testing 2026-12-01): what happened to the edits we asked for.

The browser sends the previous round together with the lawyer's decisions (nothing is stored on the
server). For every edit the lawyer accepted in that round the new version is checked:

- accepted     — our wording is in the new version (or the clause we asked to delete is gone);
- changed_ok   — the clause was changed in other words and now meets the playbook;
- changed      — the clause was changed, but the rule still needs attention;
- not_accepted — the counterparty left the text as it was.

Edits the lawyer rejected are remembered (rule → round) so they are not offered again as new, and a
clause deleted at our request is not reported as missing in the observations.
"""
import difflib
import re

ACCEPTED_SIMILARITY = 0.85


def _norm(s):
    return " ".join(re.findall(r"\w+", (s or "").lower()))


def _body(edit):
    """The edit without a leading heading line ("9. Personal Data") — the clause text to look for."""
    lines = (edit or "").strip().splitlines()
    if len(lines) > 1 and len(lines[0]) < 80 and re.match(r"^\s*(§\s*)?\d+[.)]?\s+\S", lines[0]):
        lines = lines[1:]
    return "\n".join(lines)


def _found(text, clauses):
    """True when `text` is in one of the clauses, word for word or nearly (≥ 85 % similar)."""
    t = _norm(text)
    if not t:
        return False
    for c in clauses:
        body = _norm(c["text"])
        if t in body:
            return True
        if difflib.SequenceMatcher(None, t, body, autojunk=False).ratio() >= ACCEPTED_SIMILARITY:
            return True
    return False


def _is_delete(f, edit):
    return f.get("edit_type") == "delete" or (edit or "").lower().startswith("delete the clause")


def requested_edits(previous, clauses, findings):
    """Status of each edit accepted by the lawyer in the previous round."""
    decisions = previous.get("decisions") or {}
    new_by_rule = {f["rule_id"]: f for f in findings}
    new_refs = {c["ref"] for c in clauses}
    old_by_ref = {c["ref"]: c for c in previous.get("clauses", [])}
    new_text = {c["ref"]: c["text"] for c in clauses}
    out = []
    for f in previous.get("findings", []):
        d = decisions.get(f["rule_id"]) or {}
        if d.get("decision") != "accepted" or f.get("level") == "ok":
            continue
        edit = d.get("edit") or f.get("suggested_edit", "")
        ref = f.get("clause_ref")
        nf = new_by_rule.get(f["rule_id"], {})
        level = nf.get("level", "")
        old_clause = old_by_ref.get(ref, {}).get("text", "")
        if _is_delete(f, edit):
            gone = (ref not in new_refs) or (old_clause and not _found(old_clause, clauses))
            status = "accepted" if gone else "not_accepted"
        elif _found(_body(edit), clauses):
            status = "accepted"
        else:
            unchanged = (ref and new_text.get(ref) == old_clause) or (not ref and nf.get("missing", not nf.get("clause_ref")))
            status = "not_accepted" if unchanged and level != "ok" else ("changed_ok" if level == "ok" else "changed")
        out.append({"rule_id": f["rule_id"], "topic": f.get("topic", ""), "clause_ref": ref,
                    "edit_type": "delete" if _is_delete(f, edit) else f.get("edit_type", ""),
                    "edit": edit, "status": status, "level_now": level, "round": int(previous.get("round", 1))})
    return out


def rejected_history(previous):
    """Rules whose edit the lawyer rejected in an earlier round: {rule_id: round}. Accepting later clears it."""
    hist = dict(previous.get("rejected_history") or {})
    rnd = int(previous.get("round", 1))
    for rule, d in (previous.get("decisions") or {}).items():
        if rule.startswith("OBS-"):
            continue
        if d.get("decision") == "rejected":
            hist[rule] = rnd
        elif d.get("decision") == "accepted":
            hist.pop(rule, None)
    return hist


def mark_findings(findings, history, requested):
    """Mark findings the lawyer already decided on: rejected before, or asked for before."""
    status_of = {r["rule_id"]: r for r in requested}
    for f in findings:
        if f["level"] == "ok":
            continue
        if f["rule_id"] in history:
            f["rejected_in_round"] = history[f["rule_id"]]
        r = status_of.get(f["rule_id"])
        if r and r["status"] in ("not_accepted", "changed"):
            f["requested_in_round"] = r["round"]
            f["requested_status"] = r["status"]
            f["requested_edit"] = r["edit"]


_GAP_WORDS = re.compile(r"missing|absent|skip|gap|jump|numbering|deleted|removed|brak|pomini", re.I)


def drop_deleted_clause_notes(observations, requested):
    """A clause deleted at our request is not a gap: drop observations about it being missing."""
    gone = {r["clause_ref"] for r in requested if r["edit_type"] == "delete" and r["status"] == "accepted" and r["clause_ref"]}
    if not gone:
        return observations

    def about_gone(o):
        if o.get("clause_ref") in gone:
            return True
        text = "{} {}".format(o.get("note", ""), o.get("quote", ""))
        return bool(_GAP_WORDS.search(text)) and any(
            re.search(r"(§|clause|section|paragraph|art\.?|ust\.?|punkt)\s*{}\b".format(re.escape(g)), text, re.I)
            for g in gone)

    return [o for o in observations if not about_gone(o)]
