"""Turn a contract (DOCX or plain text) into a list of numbered clauses.

Standard library only: a .docx file is a zip archive with word/document.xml inside.
"""
import io
import re
import zipfile
from xml.etree import ElementTree

W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

# "1. Purpose", "12) Term", "§ 3 Kara umowna", "§3."
HEADING_RE = re.compile(r"^\s*(?:§\s*(\d+)\.?|(\d+)[.)])\s+(.{1,120})$")


def docx_to_text(data: bytes) -> str:
    """Extract paragraphs from a .docx file as plain text, one paragraph per line."""
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        xml = zf.read("word/document.xml")
    root = ElementTree.fromstring(xml)
    lines = []
    for para in root.iter(W_NS + "p"):
        text = "".join(node.text or "" for node in para.iter(W_NS + "t"))
        lines.append(text)
    return "\n".join(lines)


def is_heading(line):
    """A numbered clause heading: short and does not end like a sentence."""
    m = HEADING_RE.match(line)
    return m if m and len(m.group(3)) <= 80 and not m.group(3).rstrip().endswith((".", ";", ",")) else None


def split_clauses(text: str):
    """Split text into clauses by top-level numbering.

    Returns a list of dicts: {"ref": "5", "heading": "Contractual penalty", "text": "..."}.
    Text before the first numbered heading becomes the "preamble" clause.
    Without any numbering, paragraphs (blank-line separated) become clauses.
    """
    clauses = []
    current = {"ref": "preamble", "heading": "Preamble", "lines": []}
    found_heading = False
    for line in text.splitlines():
        m = is_heading(line)
        if m:
            found_heading = True
            if current["lines"] or current["ref"] != "preamble":
                clauses.append(current)
            ref = m.group(1) or m.group(2)
            current = {"ref": ref, "heading": m.group(3).strip(), "lines": []}
        else:
            current["lines"].append(line)
    clauses.append(current)

    if not found_heading:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        return [
            {"ref": str(i + 1), "heading": p.split("\n")[0][:60], "text": p}
            for i, p in enumerate(paragraphs)
        ]

    result = []
    for c in clauses:
        body = "\n".join(c["lines"]).strip()
        if c["ref"] == "preamble" and not body:
            continue
        result.append({"ref": c["ref"], "heading": c["heading"], "text": body})
    return result


# Security test W3 / W4 (docs/11_security_testing.md): the input must look like a contract, and like an NDA.
MIN_WORDS = 30
NDA_CUE_RE = re.compile(r"confidential|non-?disclosure|\bnda\b|trade secret|poufn|tajemnic", re.IGNORECASE)
NOT_A_CONTRACT = ("The text is too short to be a contract ({} words). "
                  "Upload or paste the whole contract.")
NOT_AN_NDA = ("This does not look like an NDA: no words on confidentiality were found. "
              "Klauzula AI checks NDAs only, so the findings below may not apply. "
              "Claude mode was not used for this text.")


def check_contract(text):
    """W3: reject a text that is too short to be a contract (ValueError with a reason)."""
    words = len(re.findall(r"\w+", text or ""))
    if words < MIN_WORDS:
        raise ValueError(NOT_A_CONTRACT.format(words))


def looks_like_nda(text):
    """W4: an NDA always talks about confidentiality (EN or PL)."""
    return bool(NDA_CUE_RE.search(text or ""))
