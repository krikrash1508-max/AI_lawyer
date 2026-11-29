"""Observations outside the playbook (prompt-v4): things the lawyer should see that no rule covers.

The server finds gaps left in a template ("_____", "[●]") in both modes, without an LLM. Claude mode
adds its own observations; a gap in a clause that a finding already edits is not repeated here.
Observations never get a level or an edit: deciding what goes into the gap is the lawyer's job.
"""
import re

# "_____", "[●]", "[ ]", "[describe the project]", "[Austria]"; not the masking placeholders "[EMAIL_1]".
BLANK_RE = re.compile(r"_{3,}|\[(?![A-Z]+_\d+\])[^\[\]\n]{0,60}\]")
# Signature-block lines ("Name: ______") are expected to be empty until signing.
SIGNATURE_RE = re.compile(r"^\s*(?:by|name|title|date|signature|position|imię|nazwisko|data|podpis|stanowisko)\b[^:]{0,20}:",
                          re.I)
NOTE = "A gap is left in the template; decide what goes here before signing."


def _sentence_with_blank(text):
    for line in text.splitlines():
        if not BLANK_RE.search(line) or SIGNATURE_RE.match(line):
            continue
        for s in re.split(r"(?<=[.;])\s+", line):
            if BLANK_RE.search(s):
                return s.strip()
    return None


def blanks(clauses):
    """One observation per clause that has a gap outside the signature block."""
    out = []
    for c in clauses:
        quote = _sentence_with_blank(c["text"])
        if quote:
            out.append({"clause_ref": c["ref"], "quote": quote, "note": NOTE, "source": "server"})
    return out


def merge(server, model, findings):
    """Model observations first; drop server gaps already covered by the model or by a finding.

    A finding that proposes an edit to the same clause (fill a gap, amend it, delete it) already
    shows the lawyer that clause — e.g. "[Austria]" under NDA-01 governing law — so the gap is not
    repeated. The model's own observations are kept as they are.
    """
    edited = {f.get("clause_ref") for f in findings
              if f.get("clause_ref") and f.get("level") != "ok" and f.get("suggested_edit")}
    covered = {o.get("clause_ref") for o in model}
    result = [dict(o, source="model") for o in model]
    result += [o for o in server if o["clause_ref"] not in covered and o["clause_ref"] not in edited]
    return result
