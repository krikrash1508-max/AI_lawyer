"""The contract with the lawyer's accepted edits applied — for download.

The review works on masked text; the download must show the real names. So the original
files come again with the request (nothing is stored between calls), are masked and split
exactly as in the review, and every accepted edit is placed on the ORIGINAL text:
- an edit with a quote replaces that quote inside its clause;
- `delete` removes the clause; a missing clause (`add_clause`, no clause) goes to the end
  of the main contract; an edit for a clause without a quote is added at its end;
- placeholders ([NAME_1], [EMAIL_2] …) in the edit get back their original text.
The result is a .docx with real Word track changes by our company (`docx_track`); an
uploaded .docx keeps its formatting. Edits that cannot be placed are returned to the UI.
"""
import io
import re
import zipfile

from . import FILE_BREAK, docx_track, masking, parser

# The signature block after the last clause: a new clause goes before it, not after the stamps.
SIGNATURE_RE = re.compile(r"(?:{})|^[ \t]*(?:signed\b|miejscowość\b|podpis\b)".format(masking.SIGNATURE_START_RE.pattern),
                          re.I | re.M)

# Author of the revisions in Word (Review → Track Changes).
TRACK_AUTHOR = "Alpha Logistics"

PLACEHOLDER = re.compile(r"\[(?:EMAIL|PHONE|KRS|NIP|PESEL|IBAN|NAME)_\d+\]")
DELETE_WORDING = re.compile(r"\s*(?:delete|remove|strike out) (?:the|this) clause|\s*(?:usunąć|usuwa się|skreślić) (?:§|paragraf|klauzul)", re.I)


def _pattern(masked):
    """Regex that finds a masked fragment in the original text: placeholders → any text."""
    parts, pos = [], 0
    for m in PLACEHOLDER.finditer(masked):
        parts.append(_literal(masked[pos:m.start()]))
        parts.append("(.+?)")
        pos = m.end()
    parts.append(_literal(masked[pos:]))
    return "".join(parts)


def _literal(text):
    """Literal text, any run of whitespace matches any run (line breaks in .docx, double spaces)."""
    return r"\s+".join(re.escape(w) for w in re.split(r"\s+", text)) if text else ""


def _split(documents):
    """Original clause bodies with their position in each document, aligned with the masked ones."""
    texts = [d["text"].replace("\r\n", "\n") for d in documents]
    masked, _ = masking.mask(("\n\n" + FILE_BREAK + "\n\n").join(texts))
    masked_parts = masked.split(FILE_BREAK)
    if len(masked_parts) != len(texts):
        raise ValueError("Could not separate the uploaded files.")
    clauses, mapping = {}, {}
    for i, (text, mpart) in enumerate(zip(texts, masked_parts)):
        orig, mclauses = parser.split_clauses(text), parser.split_clauses(mpart.strip("\n"))
        if len(orig) != len(mclauses):
            raise ValueError("The file does not match the review; run the review again.")
        cursor = 0
        for prev, (o, m) in enumerate(zip(orig, mclauses)):
            ref = o["ref"] if not i else ("A{}".format(i) if o["ref"] == "preamble" else "A{}.{}".format(i, o["ref"]))
            start = text.find(o["text"], cursor)
            if start < 0:
                raise ValueError("Could not locate clause {} in the file.".format(ref))
            # The clause with its heading line: from the end of the previous clause body.
            clauses[ref] = {"doc": i, "start": start, "end": start + len(o["text"]), "head": cursor,
                            "masked": m["text"]}
            cursor = start + len(o["text"])
            found = re.fullmatch(_pattern(m["text"]), o["text"], re.S)
            if found:
                for ph, value in zip(PLACEHOLDER.findall(m["text"]), found.groups()):
                    mapping.setdefault(ph, value)
    return texts, clauses, mapping


def _new_clause_point(text, clauses):
    """Where a missing clause goes: after the last clause of the main contract, before its signature block."""
    if not clauses:
        return len(text.rstrip())
    last = max(clauses, key=lambda c: c["start"])
    body = text[last["start"]:last["end"]]
    m = SIGNATURE_RE.search(body)
    if not m:
        return last["end"]
    if body[:m.start()].strip():
        return last["start"] + len(body[:m.start()].rstrip())
    return len(text[:last["start"]].rstrip())  # the clause is only the signature block: right after its heading


def _accepted(review, decisions):
    """[(label, clause_ref, quote, new_text, kind)] in the order of the report."""
    out = []
    for f in review.get("findings", []):
        d = decisions.get(f["rule_id"], {})
        if f.get("level") == "ok" or d.get("decision") != "accepted":
            continue
        new = d.get("edit") or f.get("suggested_edit") or ""
        # Rule-based mode has no edit_type "delete": the playbook wording itself says "Delete the clause…".
        kind = "delete" if f.get("edit_type") == "delete" or DELETE_WORDING.match(new) else (
            "add" if f.get("edit_type") == "add_clause" or not f.get("clause_ref") else "replace")
        out.append(("{} {}".format(f["rule_id"], f.get("topic", "")), f.get("clause_ref") or "", f.get("quote") or "",
                    new, kind))
    for n, o in enumerate(review.get("observations") or [], 1):
        d = decisions.get("OBS-{}".format(n), {})
        if d.get("decision") == "accepted" and (d.get("edit") or "").strip():
            out.append(("Observation § {}".format(o.get("clause_ref") or "—"), o.get("clause_ref") or "",
                        o.get("quote") or "", d["edit"], "replace" if o.get("clause_ref") else "add"))
    return out


def apply(documents, review, decisions):
    """Return (docs, not_placed, applied).

    docs = [{filename, text, spans: [(start, end, new)], segments: [(op, text)]}], op in = + -.
    """
    texts, clauses, mapping = _split(documents)
    unmask = lambda s: PLACEHOLDER.sub(lambda m: mapping.get(m.group(0), m.group(0)), s)  # noqa: E731
    spans = {i: [] for i in range(len(texts))}  # doc -> [(start, end, new)]
    not_placed, applied = [], 0

    def add_span(doc, start, end, new, label):
        nonlocal applied
        if any(s < end and start < e or (s == e == start == end) for s, e, _ in spans[doc]):
            not_placed.append((label, "overlaps another accepted edit"))
            return
        spans[doc].append((start, end, new))
        applied += 1

    for label, ref, quote, new, kind in _accepted(review, decisions):
        new = unmask(new.strip())
        c = clauses.get(ref)
        if kind == "add" or (ref and not c and kind != "delete"):
            end = _new_clause_point(texts[0], [x for x in clauses.values() if x["doc"] == 0])
            add_span(0, end, end, "\n\n" + new, label)
        elif not c:
            not_placed.append((label, "clause § {} not found".format(ref)))
        elif kind == "delete":
            # Whole paragraphs: the blank lines before the heading, the heading, the text and its line break.
            text = texts[c["doc"]]
            start = c["head"] + (c["head"] > 0 and text[c["head"]:c["head"] + 1] == "\n")
            add_span(c["doc"], start, c["end"] + (text[c["end"]:c["end"] + 1] == "\n"), "", label)
        elif not quote.strip():
            add_span(c["doc"], c["end"], c["end"], " " + new, label)
        else:
            body = texts[c["doc"]][c["start"]:c["end"]]
            m = re.search(_pattern(quote.strip()), body, re.S)
            if m:
                add_span(c["doc"], c["start"] + m.start(), c["start"] + m.end(), new, label)
            else:
                not_placed.append((label, "the quoted text was not found in § {}".format(ref)))

    docs = []
    for i, text in enumerate(texts):
        segs, pos = [], 0
        for start, end, new in sorted(spans[i], key=lambda s: (s[0], s[1])):
            if start > pos:
                segs.append(("=", text[pos:start]))
            if end > start:
                segs.append(("-", text[start:end]))
            if new:
                segs.append(("+", new))
            pos = max(pos, end)
        segs.append(("=", text[pos:]))
        docs.append({"filename": documents[i].get("filename", ""), "text": text, "spans": spans[i], "segments": segs})
    return docs, not_placed, applied


def to_docx(documents, review, decisions, tracked=True):
    """Return (filename, bytes, content_type, not_placed): one .docx, or a .zip of them for a contract with annexes.

    documents: [{filename, text, docx: bytes or None}] — `docx` is the uploaded file, edited in place.
    """
    docs, not_placed, _ = apply(documents, review, decisions)
    files = []
    for d, src in zip(docs, documents):
        data = None
        if src.get("docx"):
            try:
                data = docx_track.track(src["docx"], d["spans"], d["text"], TRACK_AUTHOR, tracked)
            except (ValueError, KeyError, zipfile.BadZipFile):
                data = None  # unusual structure: fall back to a plain .docx built from the text
        if data is None:
            data = docx_track.track(docx_track.text_to_docx(d["text"]), d["spans"], d["text"], TRACK_AUTHOR, tracked)
        stem = re.sub(r"\.(docx|txt|md)$", "", (d["filename"] or "contract").replace(" (sample)", ""), flags=re.I)
        stem = re.sub(r"[^A-Za-z0-9.-]+", "_", stem).strip("_") or "contract"
        files.append(("{}-{}.docx".format(stem, "tracked" if tracked else "clean"), data))
    if len(files) == 1:
        return files[0][0], files[0][1], DOCX, not_placed
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in files:
            z.writestr(name, data)
    return "contract-round{}-{}.zip".format(review.get("round", 1), "tracked" if tracked else "clean"), \
        out.getvalue(), "application/zip", not_placed


DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
