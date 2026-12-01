"""The contract with the lawyer's accepted edits applied — for download.

The review works on masked text; the download must show the real names. So the original
files come again with the request (nothing is stored between calls), are masked and split
exactly as in the review, and every accepted edit is placed on the ORIGINAL text:
- an edit with a quote replaces that quote inside its clause — only the words that differ
  (`_minimal`), so Word shows "insert 'or (e) …'" rather than "delete the sentence, insert it again";
- `delete` removes the clause; a missing clause (`add_clause`, no clause) goes after the last
  clause of the main contract, before its signature block, with a numbered heading
  (`new_clause`: accepted new clauses are numbered one after another; a numbered signature
  clause moves down); an edit for a clause without a quote is added at its end;
- placeholders ([NAME_1], [EMAIL_2] …) in the edit get back their original text.
The result is a .docx with real Word track changes by our company (`docx_track`); an
uploaded .docx keeps its formatting. Edits that cannot be placed are returned to the UI.
"""
import difflib
import io
import re
import zipfile

from . import FILE_BREAK, docx_track, masking, new_clause, parser, report

SIGNATURE_RE = new_clause.SIGNATURE_RE

# Author of the revisions in Word (Review → Track Changes).
TRACK_AUTHOR = "Alpha Logistics"

PLACEHOLDER = re.compile(r"\[(?:EMAIL|PHONE|KRS|NIP|PESEL|IBAN|NAME)_\d+\]")
DELETE_WORDING = re.compile(r"\s*(?:delete|remove|strike out) (?:the|this) clause|\s*(?:usunąć|usuwa się|skreślić) (?:§|paragraf|klauzul)", re.I)


def _pattern(masked, mapping=None):
    """Regex that finds a masked fragment in the original text: placeholders → any text.

    With `mapping` a placeholder whose original is known matches exactly that text: "(.+?)" at the
    end of a quote ("represented by [NAME_1]") would match only one letter of the name.
    """
    parts, pos = [], 0
    for m in PLACEHOLDER.finditer(masked):
        parts.append(_literal(masked[pos:m.start()]))
        value = (mapping or {}).get(m.group(0))
        parts.append("({})".format(_literal(value)) if value else "(.+?)")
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


def _outside_signatures(body, m, new):
    """(quoted text, new text) cut before the signature block when a quote of the clause runs into it.

    The last clause often holds the signature block ("IN WITNESS WHEREOF…", "For and on behalf of…").
    A quote that ran past the clause into it (Claude, or a long quote) deleted the signatures with the edit.
    """
    sig = SIGNATURE_RE.search(body, m.start())
    if not sig or sig.start() >= m.end() or not body[m.start():sig.start()].strip():
        return m.group(0), new
    old = body[m.start():sig.start()].rstrip()
    cut = SIGNATURE_RE.search(new)  # the edit repeats the signature lines: keep them out of it too
    if cut and new[:cut.start()].strip():
        new = new[:cut.start()].rstrip()
    return old, new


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
    return len(text[:last["head"]].rstrip())  # the clause is only the signature block: before its heading


TOKEN = re.compile(r"\s+|\d+(?:[.,]\d+)*|\w+|[^\w\s]")  # "500,000" is one word
# A rewrite that changes more than this share of the words stays one replacement: a markup cut into
# many small pieces is harder to read than "old sentence → new sentence".
MAX_CHANGED = 0.6


def _words(old, new):
    """[(start, end, text)] inside one line `old` that turn it into `new`, word by word.

    Runs of spaces count as equal. Changes split only by one or two words are joined into one.
    """
    a, b = TOKEN.findall(old), TOKEN.findall(new)
    key = lambda toks: [" " if t.isspace() else t for t in toks]  # noqa: E731
    ops = difflib.SequenceMatcher(None, key(a), key(b), autojunk=False).get_opcodes()
    changed = [list(o) for o in ops if o[0] != "equal"
               and not all(t.isspace() for t in a[o[1]:o[2]] + b[o[3]:o[4]])]
    if not changed:
        return []
    groups = [changed[0]]
    for o in changed[1:]:
        between = a[groups[-1][2]:o[1]]
        if sum(1 for t in between if not t.isspace()) <= 2:
            groups[-1][2], groups[-1][4] = o[2], o[4]
        else:
            groups.append(o)
    words = sum(1 for t in a if not t.isspace()) or 1
    if sum(1 for g in groups for t in a[g[1]:g[2]] if not t.isspace()) / words > MAX_CHANGED:
        groups = [["replace", 0, len(a), 0, len(b)]]
    offsets = [0]
    for t in a:
        offsets.append(offsets[-1] + len(t))
    return [(offsets[g[1]], offsets[g[2]], "".join(b[g[3]:g[4]])) for g in groups]


LABEL = re.compile(r"^\s*(?:\(?[a-z]{1,2}\)|\(?\d{1,2}[.)]|[ivx]{1,4}\))\s*", re.I)


def _similar(x, y):
    """How alike two lines are, ignoring the list label: "(d) Recipient is…" ≈ "(e) Recipient is…"."""
    x, y = LABEL.sub("", " ".join(x.split())), LABEL.sub("", " ".join(y.split()))
    return difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() if x or y else 1.0


def _pair_lines(a, b):
    """Pairs (i, j) of matching lines, in order (best total similarity, each pair at least 0.5)."""
    n, m = len(a), len(b)
    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            r = _similar(a[i], b[j])
            best[i][j] = max(best[i + 1][j], best[i][j + 1], best[i + 1][j + 1] + r if r >= 0.5 else 0)
    pairs, i, j = [], 0, 0
    while i < n and j < m:
        r = _similar(a[i], b[j])
        if r >= 0.5 and best[i][j] == best[i + 1][j + 1] + r:
            pairs.append((i, j))
            i, j = i + 1, j + 1
        elif best[i][j] == best[i + 1][j]:
            i += 1
        else:
            j += 1
    return pairs


def _minimal(old, new):
    """[(start, end, text)] inside `old` that turn it into `new`.

    Paragraph by paragraph first (one line = one paragraph in .docx text), so a change never runs
    across a paragraph end — Word would join the paragraphs ("(c) …, (d) …" in one). Matching lines
    are compared word by word; a new line becomes a new paragraph after the line before it (a new
    list item, formatted like it); a line that is gone is deleted as a whole paragraph.
    If the edit has no line breaks where the quote has some (the model wrote it as one line), the
    paragraphs are kept: words are compared over the whole text and no paragraph end is deleted.
    """
    starts, pos = [], 0
    a = old.split("\n")
    for line in a:
        starts.append(pos)
        pos += len(line) + 1
    b = new.strip("\n").split("\n")
    if len(a) > 1 and len(b) == 1:
        spans = []
        for s, e, t in _words(old, new):
            breaks = [k for k in range(s, e) if old[k] == "\n"]
            if not breaks:
                spans.append((s, e, t))
                continue
            spans.append((s, breaks[0], t))  # the new words go into the first paragraph
            for k, nxt in zip(breaks, breaks[1:] + [e]):
                if nxt > k + 1:
                    spans.append((k + 1, nxt, ""))  # the rest of the text, but not the paragraph end
        return spans
    pairs = _pair_lines(a, b)
    spans = []
    for i, j in pairs:
        spans += [(starts[i] + s, starts[i] + e, t) for s, e, t in _words(a[i], b[j])]
    # Lines of the edit without a pair: new paragraphs after the paragraph before them.
    paired_new = {j: i for i, j in pairs}
    prev_old, pending = None, []

    def flush(after):
        if not pending:
            return
        if after is None:  # before the first line of the quote: in front of it, in the same paragraph
            spans.append((0, 0, " ".join(pending) + " "))
        else:
            at = starts[after] + len(a[after])
            spans.append((at, at, "".join("\n" + x for x in pending)))
        pending.clear()

    for j, line in enumerate(b):
        if j in paired_new:
            flush(prev_old)
            prev_old = paired_new[j]
        else:
            pending.append(line)
    flush(prev_old)
    # Lines of the quote without a pair: deleted, each with its paragraph end (before it).
    paired_old = {i for i, _ in pairs}
    for i, line in enumerate(a):
        if i not in paired_old:
            spans.append((starts[i] - 1, starts[i] + len(line), "") if i else (0, len(line) + (len(a) > 1), ""))
    return sorted(spans)


def _accepted(review, decisions):
    """[(label, clause_ref, quote, new_text, kind, clause_title)] in the order of the report."""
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
                    new, kind, f.get("clause_title") or ""))
    # Two edits of one sentence where one is inside the other (W8): only the fuller one is applied.
    into = report.absorbed_edits([(n, x[1], x[2], x[3]) for n, x in enumerate(out) if x[4] == "replace"])
    out = [x for n, x in enumerate(out) if n not in into]
    for n, o in enumerate(review.get("observations") or [], 1):
        # Unchanged text → nothing to do; a cleared field → the quoted text is deleted (report.observation_edit).
        new = report.observation_edit(o, decisions.get("OBS-{}".format(n)))
        if new is not None:
            out.append(("Observation § {}".format(o.get("clause_ref") or "—"), o.get("clause_ref") or "",
                        o.get("quote") or "", new, "replace" if o.get("clause_ref") else "add", ""))
    return out


def apply(documents, review, decisions):
    """Return (docs, not_placed, applied).

    docs = [{filename, text, spans: [(start, end, new)], segments: [(op, text)]}], op in = + -.
    """
    texts, clauses, mapping = _split(documents)
    unmask = lambda s: PLACEHOLDER.sub(lambda m: mapping.get(m.group(0), m.group(0)), s)  # noqa: E731
    spans = {i: [] for i in range(len(texts))}  # doc -> [(start, end, new)]
    not_placed, applied = [], 0

    def add_span(doc, start, end, new, label, parts=None):
        """One accepted edit; `parts` = its pieces [(start, end, new)] when only some words change."""
        nonlocal applied
        parts = parts or [(start, end, new)]
        # Two rules on one sentence with one combined edit (prompt-v4.3): the same change, applied once.
        if all(p in spans[doc] for p in parts):
            applied += 1
            return
        if any(s < e2 and s2 < e or (s == e == s2 == e2) for s, e, _ in spans[doc] for s2, e2, _ in parts):
            not_placed.append((label, "overlaps another accepted edit"))
            return
        spans[doc].extend(parts)
        applied += 1

    main = sorted((dict(x, ref=r, text=texts[0][x["start"]:x["end"]]) for r, x in clauses.items() if x["doc"] == 0),
                  key=lambda x: x["start"])
    number, moved = new_clause.numbering(main)
    style = new_clause.heading_style(texts[0])
    new_clauses = []  # all go to one point, one after another: a single insertion
    for label, ref, quote, new, kind, title in _accepted(review, decisions):
        new = unmask(new.strip())
        c = clauses.get(ref)
        if kind == "add" or (ref and not c and kind != "delete"):
            new_clauses.append(new_clause.with_heading(new, number + len(new_clauses), title, style))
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
            m = (re.search(_pattern(quote.strip(), mapping), body, re.S)
                 or re.search(_pattern(quote.strip()), body, re.S))  # e.g. a name in another grammatical case
            if m:
                old, new = _outside_signatures(body, m, new)
                base = c["start"] + m.start()
                parts = [(base + s, base + e, t) for s, e, t in _minimal(old, new)]
                if parts:
                    add_span(c["doc"], base, base + len(old), new, label, parts)
                else:
                    not_placed.append((label, "the edit does not change the text of § {}".format(ref)))
            else:
                not_placed.append((label, "the quoted text was not found in § {}".format(ref)))

    added = len(new_clauses)
    if new_clauses:
        end = _new_clause_point(texts[0], main)
        spans[0].append((end, end, "".join("\n\n" + x for x in new_clauses)))
        applied += added
    if moved and added:  # "9. Signatures" → "10. Signatures" after one new clause
        c = clauses[moved]
        head = texts[0][c["head"]:c["start"]]
        m = re.search(r"(?m)^\s*(?:§\s*)?({})(?=[.)\s])".format(moved), head)
        if m:
            spans[0].append((c["head"] + m.start(1), c["head"] + m.end(1), str(int(moved) + added)))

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
