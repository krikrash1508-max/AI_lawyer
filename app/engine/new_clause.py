"""Heading and number of a new clause (`add_clause`), in the contract's own style (FR-025).

A new clause always starts with a heading line "<number> <title>", formatted like the contract's
clause headings ("8. Personal Data", "§ 8. Dane osobowe", "8) PERSONAL DATA"):
- the number follows the last clause of the main contract; when that clause is only the signature
  block ("9. Signatures" / "IN WITNESS WHEREOF…"), new clauses take its number and it moves down;
- several new clauses are numbered one after another;
- the title is the model's `clause_title` (Claude mode), the heading line the lawyer wrote, or the
  playbook rule's `heading` in the contract's language (rule-based mode).
The heading is put into the edit text itself, so the lawyer sees and can change it on the card.
"""
import re

from . import masking, parser

# The signature block: a new clause goes before it, not after the stamps.
SIGNATURE_RE = re.compile(
    r"(?:{})|^[ \t]*(?:signed\b|executed\b|as witness\b|miejscowość\b|podpis\b|podpisy stron\b|"
    r"strona ujawniająca\s*:|strona otrzymująca\s*:)".format(masking.SIGNATURE_START_RE.pattern), re.I | re.M)

PL_CHARS = re.compile(r"[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]")


def language(text):
    """'pl' or 'en' — by the share of Polish letters."""
    letters = sum(1 for ch in text if ch.isalpha()) or 1
    return "pl" if len(PL_CHARS.findall(text)) / letters > 0.004 else "en"


def is_signature_only(body):
    m = SIGNATURE_RE.search(body)
    return bool(m) and not body[:m.start()].strip()


def heading_style(text):
    """(prefix template with {n}, upper-case titles?) from the last clause heading of the contract."""
    last = None
    for line in text.splitlines():
        m = parser.is_heading(line)
        if m:
            last = (line, m)
    if not last:
        return "{n}. ", False
    line, m = last
    prefix = re.sub(r"\d+", "{n}", line[m.start():m.start(3)].lstrip(), count=1)
    title = m.group(3).strip()
    return prefix, title.isupper() and any(ch.isalpha() for ch in title)


def numbering(clauses):
    """(first number for a new clause, ref of a signature-only clause that moves down or None).

    clauses: [{"ref", "text"}] of the main contract, in order.
    """
    numbered = [c for c in clauses if str(c.get("ref", "")).isdigit()]
    if not numbered:
        return 1, None
    last = numbered[-1]
    if is_signature_only(last.get("text", "")):
        return int(last["ref"]), last["ref"]
    return max(int(c["ref"]) for c in numbered) + 1, None


def split_heading(edit):
    """(title of the heading line or None, the clause text without it)."""
    first, _, rest = edit.strip().partition("\n")
    m = parser.is_heading(first)
    if m:
        return m.group(3).strip(), rest.strip()
    return None, edit.strip()


def with_heading(edit, number, title, style):
    """The edit with its heading line "<number> <title>" in the contract's style."""
    own, body = split_heading(edit)
    title = (own or title or "").strip().rstrip(".")
    prefix, upper = style
    if upper:
        title = title.upper()
    return "{}{}\n{}".format(prefix.format(n=number), title, body).strip() if title else body


def playbook_title(rule, lang):
    heading = (rule or {}).get("heading") or {}
    return heading.get(lang) or heading.get("en") or (rule or {}).get("topic", "")


def annotate(findings, clauses, text, playbook):
    """Put a numbered heading into the edit of every `add_clause` finding, in report order."""
    by_id = {r["id"]: r for r in playbook["rules"]}
    lang, style = language(text), heading_style(text)
    number, _ = numbering([c for c in clauses if not str(c.get("ref", "")).startswith("A")])
    for f in findings:
        if f.get("edit_type") != "add_clause" or not f.get("suggested_edit"):
            continue
        title = f.get("clause_title") or playbook_title(by_id.get(f["rule_id"]), lang)
        f["clause_title"] = split_heading(f["suggested_edit"])[0] or title
        f["suggested_edit"] = with_heading(f["suggested_edit"], number, f["clause_title"], style)
        number += 1
