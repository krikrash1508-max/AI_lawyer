"""Legal sources for each finding: BM25 keyword search over docs/rag/sources/ (ADR-0009).

The same Markdown library is uploaded to NotebookLM (docs/rag/README.md). Here it is
searched locally with BM25 — Python standard library only, no keys, nothing leaves the server.

- Each `## ` or `### ` section of a source file is one passage.
- The query for a finding is built from its playbook rule: topic, bilingual keywords
  (EN + PL, to bridge English contracts and Polish statutes) and the legal basis.
- Excerpts are returned verbatim from the library — nothing is generated (NFR-008).

A file is left out of the search if its header contains `search: false` (e.g. the list of links).
"""
import math
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCES_DIR = ROOT / "docs" / "rag" / "sources"
PLAYBOOK_FILE = "01_playbook_nda.md"  # the card already shows the playbook, so findings get law excerpts
MAX_EXCERPT = 700  # characters shown per excerpt (the cut is marked with "…")
K1, B = 1.5, 0.75
STEM = 5  # crude stemming: first 5 letters, works for English and Polish word endings

STOPWORDS = set("""
a an the and or of to in on for by with is are be as at it its this that from any all not no
shall may which who where when if than other such per under into out
i w z na do o od po za ze się nie jest są lub oraz albo że to ten ta te jak przez dla przy
""".split())


def _norm(text):
    text = text.lower().replace("ł", "l")
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def tokens(text):
    out = []
    for t in re.findall(r"[a-z0-9]+", _norm(text)):
        if t in STOPWORDS or (len(t) < 2 and not t.isdigit()):
            continue
        out.append(t if t.isdigit() else t[:STEM])
    return out


def _front_matter(text):
    """Split the `---` header from the body; return (fields, body)."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip('"')
    return fields, text[m.end():]


def load_passages(folder=SOURCES_DIR):
    passages = []
    for path in sorted(Path(folder).glob("*.md")):
        fields, body = _front_matter(path.read_text(encoding="utf-8"))
        if fields.get("search") == "false":
            continue
        heading, lines = None, []

        def flush():
            text = "\n".join(lines).strip()
            if heading and text:
                passages.append({"source": fields.get("title", path.stem), "file": path.name,
                                 "url": fields.get("source_url", ""), "section": heading, "text": text})

        for line in body.splitlines():
            m = re.match(r"#{2,3}\s+(.*)", line)
            if m:
                flush()
                heading, lines = m.group(1).strip(), []
            elif heading:
                lines.append(line)
        flush()
    return passages


class Index:
    def __init__(self, passages):
        self.passages = passages
        self.docs = [tokens(p["section"] + "\n" + p["text"]) for p in passages]
        self.avgdl = sum(map(len, self.docs)) / len(self.docs) if self.docs else 0
        df = {}
        for d in self.docs:
            for t in set(d):
                df[t] = df.get(t, 0) + 1
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self.tf = [{} for _ in self.docs]
        for tf, d in zip(self.tf, self.docs):
            for t in d:
                tf[t] = tf.get(t, 0) + 1

    def search(self, query, k=3, per_file=2, exclude=(), min_share=0.35):
        """Top passages for `query`; at most `per_file` per file. Results after the second one
        are kept only if they score at least `min_share` of the best one (avoids weak matches)."""
        q = list(dict.fromkeys(tokens(query)))
        scored = []
        for i, (tf, d) in enumerate(zip(self.tf, self.docs)):
            if self.passages[i]["file"] in exclude:
                continue
            s = 0.0
            for t in q:
                f = tf.get(t)
                if f:
                    s += self.idf[t] * f * (K1 + 1) / (f + K1 * (1 - B + B * len(d) / self.avgdl))
            if s > 0:
                scored.append((s, i))
        scored.sort(key=lambda x: (-x[0], x[1]))
        out, used = [], {}
        for s, i in scored:
            p = self.passages[i]
            if used.get(p["file"], 0) >= per_file:
                continue
            if len(out) >= 2 and s < min_share * scored[0][0]:
                break
            used[p["file"]] = used.get(p["file"], 0) + 1
            text = p["text"]
            if len(text) > MAX_EXCERPT:
                text = text[:MAX_EXCERPT].rsplit(" ", 1)[0] + " …"
            out.append(dict(p, text=text, score=round(s, 2)))
            if len(out) == k:
                break
        return out


_index = None


def index():
    global _index
    if _index is None:
        _index = Index(load_passages())
    return _index


def rule_query(rule):
    kw = rule.get("keywords", {})
    return " ".join([rule.get("topic", "")] + kw.get("en", []) + kw.get("pl", []) + [rule.get("legal_basis", "")])


def sources_for(rule, k=3):
    """2–3 verbatim excerpts (with source name) that explain a playbook rule."""
    return index().search(rule_query(rule), k=k, exclude=(PLAYBOOK_FILE,))


def playbook_markdown(playbook, updated):
    """Readable form of the playbook for the source library (docs/rag/sources/01_playbook_nda.md)."""
    lines = [
        "---",
        'title: "{}"'.format(playbook["title"]),
        "version: {}".format(playbook["version"]),
        "status: draft",
        "owner: TBD",
        "updated: {}".format(updated),
        "---",
        "",
        "# {} — readable form".format(playbook["title"]),
        "",
        "Generated from `app/playbooks/nda_pl.json` by `python3 app/build_rag_sources.py` — do not edit by hand.",
        "Status: {}. {}".format(playbook["status"], playbook.get("legal_basis_status", "")),
        "",
    ]
    if playbook.get("scope"):
        lines += ["Scope: {}".format(playbook["scope"]), ""]
    ours = playbook.get("our_company")
    if ours:
        lines += ["Our company: {} (also: {}), seat: {}. {}".format(
            ours["name"], ", ".join(ours.get("aliases", [])), ours.get("seat", ""), ours.get("note", "")), ""]
    for r in playbook["rules"]:
        kw = r.get("keywords", {})
        lines += [
            "## {} — {}".format(r["id"], r["topic"]),
            "",
            "Rule: {}".format(r["standard"]),
            "",
            "Red flag: {}".format(r["red_flag"]),
            "",
            "Why it matters: {}".format(r.get("why", "")),
            "",
            "Legal basis (to verify): {}".format(r.get("legal_basis", "")),
            "",
            "Recommended edit: {}".format(r["suggested_edit"]),
            "",
            "Keywords: EN — {}; PL — {}.".format(", ".join(kw.get("en", [])), ", ".join(kw.get("pl", []))),
            "",
        ]
    return "\n".join(lines)
