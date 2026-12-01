"""The contract with edits as a .docx with real Word track changes (w:ins / w:del).

Works on the uploaded .docx itself, so its formatting stays; pasted text or a .txt file is
first turned into a plain .docx. Positions come from `parser.docx_to_text`: one paragraph
(w:p) per line, the text of its w:t nodes in order. An edit is (start, end, new_text) in
those positions:
- the runs in [start, end) are split at the edges and wrapped in <w:del> (w:t → w:delText);
  a paragraph whose line break is inside the range gets a deleted paragraph mark;
- new text goes into a new run inside <w:ins> right after the deleted text, with the
  formatting of the run before it; text that starts with a line break becomes new paragraphs
  (a new clause, "\n\n…"); at the end of a paragraph, the lines after a line break become paragraphs
  formatted like it, numbering included (a new list item "(e) …").
With tracked=False the same edits are applied without revision marks (a clean copy).
Standard library only (ADR-0004).
"""
import copy
import io
import re
import zipfile
from datetime import datetime, timezone
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

from . import parser

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"


def q(tag):
    return "{%s}%s" % (W, tag)


class _Doc:
    def __init__(self, root, author, tracked):
        self.root, self.author, self.tracked = root, author, tracked
        self.date = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.next_id = 90000

    # ---------- map of positions ----------
    def paragraphs(self):
        self.parent = {c: p for p in self.root.iter() for c in p}
        out, pos = [], 0
        for p in self.root.iter(q("p")):
            start, nodes = pos, []
            for t in p.iter(q("t")):
                n = len(t.text or "")
                nodes.append((t, pos, pos + n))
                pos += n
            out.append({"p": p, "start": start, "end": pos, "nodes": nodes})
            pos += 1  # the line break between paragraphs
        return out

    def text(self):
        return "\n".join("".join(t.text or "" for t, _, _ in p["nodes"]) for p in self.paragraphs())

    def revision(self, kind):
        self.next_id += 1
        return ET.Element(q(kind), {q("id"): str(self.next_id), q("author"): self.author, q("date"): self.date})

    # ---------- splitting runs ----------
    def _split_run(self, run, idx, k):
        """Split `run` inside its child `idx` (a w:t) after k characters; the right part follows as a new run."""
        children = list(run)
        t = children[idx]
        right = copy.deepcopy(run)
        rchildren = list(right)
        for c in children[idx + 1:]:
            run.remove(c)
        rt = rchildren[idx]
        t.text, rt.text = (t.text or "")[:k], (t.text or "")[k:]
        t.set(XML_SPACE, "preserve")
        rt.set(XML_SPACE, "preserve")
        for c in rchildren[:idx]:
            if c.tag != q("rPr"):
                right.remove(c)
        if not t.text:
            run.remove(t)
        if not rt.text:
            right.remove(rt)
        parent = self.parent[run]
        parent.insert(list(parent).index(run) + 1, right)

    def split_at(self, off):
        for para in self.paragraphs():
            if not para["start"] <= off <= para["end"]:
                continue
            nodes = para["nodes"]
            for i, (t, s, e) in enumerate(nodes):
                run = self.parent[t]
                if run.tag != q("r"):
                    raise ValueError("Unexpected document structure.")
                if s < off < e:
                    self._split_run(run, list(run).index(t), off - s)
                    return
                # the edge falls between two w:t of one run → split the run there
                if e == off and i + 1 < len(nodes) and self.parent[nodes[i + 1][0]] is run:
                    self._split_run(run, list(run).index(t), len(t.text or ""))
                    return
            return

    # ---------- paragraph marks ----------
    def mark(self, p, kind):
        ppr = p.find(q("pPr"))
        if ppr is None:
            ppr = ET.Element(q("pPr"))
            p.insert(0, ppr)
        rpr = ppr.find(q("rPr"))
        if rpr is None:
            rpr = ET.Element(q("rPr"))
            tail = [i for i, c in enumerate(ppr) if c.tag in (q("sectPr"), q("pPrChange"))]
            ppr.insert(tail[0] if tail else len(ppr), rpr)
        rpr.insert(0, self.revision(kind))

    # ---------- one edit ----------
    def edit(self, start, end, new):
        self.split_at(start)  # also for a pure insertion: it goes exactly here, not at the start of the run
        if end > start:
            self.split_at(end)
            self.delete(start, end)
        if new:
            self.insert(start, new)

    def delete(self, start, end):
        paras = self.paragraphs()
        runs = []
        for para in paras:
            for t, s, e in para["nodes"]:
                if start <= s and e <= end and e > s and self.parent[t] not in runs:
                    runs.append(self.parent[t])
        for run in runs:
            parent = self.parent[run]
            if self.tracked:
                d = self.revision("del")
                parent.insert(list(parent).index(run), d)
                parent.remove(run)
                d.append(run)
                for c in run.iter():
                    if c.tag == q("t"):
                        c.tag = q("delText")
                    elif c.tag == q("instrText"):
                        c.tag = q("delInstrText")
            else:
                parent.remove(run)
        marked = [i for i, para in enumerate(paras[:-1]) if start <= para["end"] < end]
        if self.tracked:
            for i in marked:
                self.mark(paras[i]["p"], "del")
            return
        removed = set()
        for i in reversed(marked):
            p = paras[i]["p"]
            if paras[i]["start"] >= start:  # the whole paragraph is deleted
                self.parent[p].remove(p)
                removed.add(i)
                continue
            nxt = next((j for j in range(i + 1, len(paras)) if j not in removed), None)
            if nxt is not None:  # join the rest of the next paragraph to this one
                np_ = paras[nxt]["p"]
                for c in list(np_):
                    if c.tag != q("pPr"):
                        np_.remove(c)
                        p.append(c)
                self.parent[np_].remove(np_)
                removed.add(nxt)

    def _run(self, text, rpr):
        r = ET.Element(q("r"))
        if rpr is not None:
            rpr = copy.deepcopy(rpr)
            for c in list(rpr):
                if c.tag in (q("ins"), q("del"), q("rPrChange")):
                    rpr.remove(c)
            r.append(rpr)
        for i, line in enumerate(text.split("\n")):
            if i:
                r.append(ET.Element(q("br")))
            if line:
                t = ET.SubElement(r, q("t"))
                t.text = line
                t.set(XML_SPACE, "preserve")
        return r

    def _wrap(self, run):
        if not self.tracked:
            return run
        ins = self.revision("ins")
        ins.append(run)
        return ins

    def insert(self, off, new):
        paras = self.paragraphs()
        para = next((p for p in paras if p["start"] <= off <= p["end"]), paras[-1])
        p = para["p"]
        before = [t for t, s, e in para["nodes"] if e == off and e > s]
        rpr_from = self.parent[before[-1]] if before else (self.parent[para["nodes"][0][0]] if para["nodes"] else None)
        rpr = rpr_from.find(q("rPr")) if rpr_from is not None else None

        if new.startswith("\n\n"):  # new paragraphs after this one (a new clause, after a blank line)
            # A heading line looks like the nearest clause heading above (e.g. "Heading 1"), other lines like
            # this paragraph (the clause text).
            text_of = lambda para_: "".join(t.text or "" for t, _, _ in para_["nodes"])  # noqa: E731
            idx = paras.index(para)
            heading = next((paras[j]["p"] for j in range(idx, -1, -1) if parser.is_heading(text_of(paras[j]))), None)
            container = self.parent[p]
            at = list(container).index(p) + 1
            for line in new.strip("\n").split("\n"):
                tpl = heading if heading is not None and parser.is_heading(line) else p
                ppr = tpl.find(q("pPr"))
                first_run = tpl.find(".//" + q("r"))
                rpr = first_run.find(q("rPr")) if first_run is not None else None
                np_ = ET.Element(q("p"))
                if ppr is not None:
                    nppr = copy.deepcopy(ppr)
                    for c in list(nppr):
                        if c.tag in (q("sectPr"), q("numPr"), q("pPrChange"), q("rPr")):
                            nppr.remove(c)
                    np_.append(nppr)
                if self.tracked:
                    self.mark(np_, "ins")
                if line:
                    np_.append(self._wrap(self._run(line, rpr)))
                container.insert(at, np_)
                at += 1
            return

        if "\n" in new and off == para["end"]:
            # A new list item at the end of a paragraph ("…remedy; or" + "(e) …"): the lines after the first
            # become paragraphs formatted like this one, numbering and indent included.
            first, *rest = new.split("\n")
            if first:
                self.insert(off, first)
            container = self.parent[p]
            at = list(container).index(p) + 1
            ppr = p.find(q("pPr"))
            for line in rest:
                np_ = ET.Element(q("p"))
                if ppr is not None:
                    nppr = copy.deepcopy(ppr)
                    for c in list(nppr):
                        if c.tag in (q("sectPr"), q("pPrChange"), q("rPr")):
                            nppr.remove(c)
                    np_.append(nppr)
                if self.tracked:
                    self.mark(np_, "ins")
                if line:
                    np_.append(self._wrap(self._run(line, rpr)))
                container.insert(at, np_)
                at += 1
            return

        node = self._wrap(self._run(new, rpr))
        if before:
            run = self.parent[before[-1]]
            parent = self.parent[run]
            at = list(parent).index(run) + 1
        else:  # start of the paragraph
            parent = p
            at = 1 if len(p) and p[0].tag == q("pPr") else 0
        while at < len(parent) and parent[at].tag == q("del"):  # after the deleted text, as Word does
            at += 1
        parent.insert(at, node)


# Track changes already in the uploaded file (e.g. the counterparty's version): accepting them is what
# the review assumes (`parser.docx_to_text` reads w:t, not w:delText), so the clean copy does the same.
_REMOVED = {"del", "moveFrom"}            # deleted / moved-away content
_UNWRAPPED = {"ins", "moveTo"}            # inserted / moved-here content stays, its wrapper goes
_DROPPED = {"rPrChange", "pPrChange", "sectPrChange", "tblPrChange", "tblPrExChange", "tblGridChange",
            "trPrChange", "tcPrChange", "numberingChange", "cellIns", "cellDel", "cellMerge",
            "moveFromRangeStart", "moveFromRangeEnd", "moveToRangeStart", "moveToRangeEnd"}
_MARKERS = (q("rPr"), q("trPr"))          # inside these, w:ins / w:del only mark a paragraph mark, run or row


def accept_revisions(root):
    """Accept every tracked change in document.xml in place: Word's "Accept All Changes"."""
    parent = {c: p for p in root.iter() for c in p}
    rows, joined = [], []
    for el in list(root.iter()):
        tag = el.tag.split("}")[-1]
        host = parent.get(el)
        if host is None:
            continue
        if host.tag in _MARKERS and tag in _REMOVED | _UNWRAPPED:
            host.remove(el)
            if tag == "del" and host.tag == q("trPr"):
                rows.append(parent[host])          # a deleted table row
            elif tag == "del" and parent.get(host) is not None and parent[host].tag == q("pPr"):
                joined.append(parent[parent[host]])  # a deleted paragraph mark: join with the next paragraph
        elif tag in _DROPPED:
            host.remove(el)
        elif tag in _REMOVED:
            host.remove(el)
        elif tag in _UNWRAPPED:
            at = list(host).index(el)
            host.remove(el)
            for i, child in enumerate(list(el)):
                host.insert(at + i, child)
                parent[child] = host
    for row in rows:
        if row in parent:
            parent[row].remove(row)
    for p in joined:
        host = parent.get(p)
        if host is None or p not in list(host):
            continue
        siblings = list(host)
        nxt = siblings[siblings.index(p) + 1] if siblings.index(p) + 1 < len(siblings) else None
        if nxt is None or nxt.tag != q("p"):
            continue
        ppr, nppr = p.find(q("pPr")), nxt.find(q("pPr"))
        if ppr is not None:
            p.remove(ppr)
        if nppr is not None:                       # the joined paragraph keeps the next paragraph's mark, as in Word
            nxt.remove(nppr)
            p.insert(0, nppr)
        for child in list(nxt):
            p.append(child)
        host.remove(nxt)
        for later in joined:                       # a chain of joined paragraphs continues from p
            if later is nxt:
                joined[joined.index(later)] = p


def _serialize(root, original):
    """ElementTree drops unused namespace declarations, but mc:Ignorable still names them: keep the original root tag."""
    out = ET.tostring(root, encoding="UTF-8", xml_declaration=True)
    first = re.compile(rb"<(?![?!])[^>]*>")
    orig_tag, new_tag = first.search(original).group(0), first.search(out)
    extra = [d for d in re.findall(rb'xmlns(?::[\w.-]+)?="[^"]*"', new_tag.group(0))
             if d.split(b"=")[0] + b"=" not in orig_tag]
    tag = orig_tag[:-1] + b"".join(b" " + d for d in extra) + b">"
    return out[:new_tag.start()] + tag + out[new_tag.end():]


def track(docx_bytes, edits, expected_text, author, tracked=True):
    """Apply edits [(start, end, new)] to a .docx; ValueError if its text differs from expected_text."""
    with zipfile.ZipFile(io.BytesIO(docx_bytes)) as zin:
        original = zin.read("word/document.xml")
        for _, (prefix, uri) in ET.iterparse(io.BytesIO(original), events=["start-ns"]):
            if prefix:
                try:
                    ET.register_namespace(prefix, uri)
                except ValueError:  # "ns0"-style prefixes are reserved by ElementTree
                    pass
        doc = _Doc(ET.fromstring(original), author, tracked)
        if any(p.find(".//" + q("p")) is not None for p in doc.root.iter(q("p"))):
            raise ValueError("Paragraphs inside paragraphs (text boxes) are not supported.")
        if doc.text() != expected_text:
            raise ValueError("The .docx text does not match the review.")
        for start, end, new in sorted(edits, key=lambda e: (e[0], e[1]), reverse=True):
            doc.edit(start, end, new)
        if not tracked:
            accept_revisions(doc.root)  # a clean copy has no revision marks, also none from the uploaded file
        xml = _serialize(doc.root, original)
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                zout.writestr(item, xml if item.filename == "word/document.xml" else zin.read(item.filename))
    return out.getvalue()


def text_to_docx(text):
    """A plain .docx, one paragraph per line (the same lines `parser.docx_to_text` gives back)."""
    paras = "".join('<w:p><w:r><w:t xml:space="preserve">{}</w:t></w:r></w:p>'.format(escape(line)) if line
                    else "<w:p/>" for line in text.split("\n"))
    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="{}"><w:body>{}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
                '<w:pgMar w:top="1417" w:right="1417" w:bottom="1417" w:left="1417" w:header="708" w:footer="708"'
                ' w:gutter="0"/></w:sectPr></w:body></w:document>').format(W, paras)
    styles = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="{}"><w:docDefaults>'
              '<w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="22"/>'
              '</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="60" w:line="264" w:lineRule="auto"/>'
              '</w:pPr></w:pPrDefault></w:docDefaults></w:styles>').format(W)
    files = {
        "[Content_Types].xml": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.'
        'wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/'
        'vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>',
        "_rels/.rels": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
        'officeDocument" Target="word/document.xml"/></Relationships>',
        "word/_rels/document.xml.rels": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
        'styles" Target="styles.xml"/></Relationships>',
        "word/document.xml": document,
        "word/styles.xml": styles,
    }
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, body in files.items():
            z.writestr(name, body)
    return out.getvalue()
