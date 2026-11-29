"""Observations outside the playbook (prompt-v4): things the lawyer should see that no rule covers.

The server finds gaps left in a template ("_____", "[●]") in both modes, without an LLM. Claude mode
adds its own observations; a gap that a finding already fills (fill_blank) is not repeated here.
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
    """Model observations first; drop server gaps already covered by the model or filled by a finding."""
    filled = {f.get("clause_ref") for f in findings if f.get("edit_type") == "fill_blank"}
    covered = {o.get("clause_ref") for o in model}
    result = [dict(o, source="model") for o in model]
    result += [o for o in server if o["clause_ref"] not in covered and o["clause_ref"] not in filled]
    return result
