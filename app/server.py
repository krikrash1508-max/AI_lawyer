"""Klauzula AI v0.2 — local web server (Python standard library only).

Run:  python3 app/server.py   → open http://localhost:8000
"""
import base64
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import engine  # noqa: E402
from engine import limits, parser, redline, report  # noqa: E402

APP_DIR = Path(__file__).resolve().parent
STATIC = APP_DIR / "static"
SAMPLES = APP_DIR / "samples"
MAX_UPLOAD = 5 * 1024 * 1024
CONTENT_TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8",
                 ".js": "application/javascript; charset=utf-8", ".svg": "image/svg+xml",
                 ".png": "image/png"}
CLAUDE_DAILY_LIMIT = int(os.environ.get("AI_LAWYER_CLAUDE_DAILY_LIMIT", 15))
# Shared NotebookLM notebook for follow-up questions (ADR-0009); buttons are hidden when unset. Only https links.
_nb = os.environ.get("NOTEBOOKLM_URL", "").strip()
NOTEBOOKLM_URL = _nb if _nb.startswith("https://") else ""
claude_limit = limits.DailyLimit(CLAUDE_DAILY_LIMIT)
LIMIT_NOTE = ("Daily limit of {} Claude reviews reached; used the rule-based check. "
              "Claude mode is available again tomorrow.").format(CLAUDE_DAILY_LIMIT)


MAX_FILES = 10  # main contract + up to 9 annexes, 5 MB in total (ADR-0013)
DOWNLOADS = ("/api/export", "/api/contract")  # answers that are files; they also take a form post
FORM_FIELD = b"payload="


def file_text(file_b64, filename):
    """Text of one uploaded file; ValueError with a reason the lawyer can act on."""
    try:
        data = base64.b64decode(file_b64 or "", validate=True)
    except ValueError:
        raise ValueError("The file could not be read.")
    if len(data) > MAX_UPLOAD:
        raise ValueError("The file is larger than 5 MB.")
    name = (filename or "").lower()
    if name.endswith(".docx"):
        try:
            text = parser.docx_to_text(data)
        except Exception:  # not a zip, no word/document.xml, broken XML
            raise ValueError("Not a valid .docx file.")
    elif name.endswith((".txt", ".md")):
        text = data.decode("utf-8", errors="replace")
    else:
        raise ValueError("Upload a .docx or .txt file, or paste the text.")
    if not text.strip():
        raise ValueError("The file has no text.")
    return text


def document_text(payload, prefix=""):
    """Get contract text from {text} or {file_b64, filename}."""
    if payload.get(prefix + "text"):
        return payload[prefix + "text"]
    return file_text(payload.get(prefix + "file_b64", ""), payload.get(prefix + "filename", ""))


def documents(payload):
    """The main contract and its annexes from {files: [{file_b64, filename}]} (ADR-0013)."""
    files = payload.get("files") or []
    if not files:
        return None
    if len(files) > MAX_FILES:
        raise ValueError("Upload at most {} files: the contract and its annexes.".format(MAX_FILES))
    docs = []
    for f in files:
        try:
            docs.append({"filename": f.get("filename", ""), "text": file_text(f.get("file_b64"), f.get("filename"))})
        except ValueError as exc:
            raise ValueError("{}: {}".format(f.get("filename", "file"), exc))
    return docs


class Handler(BaseHTTPRequestHandler):
    def _visitor(self):
        # On Render the visitor's IP comes first in X-Forwarded-For; locally — the socket address.
        forwarded = self.headers.get("X-Forwarded-For", "")
        return forwarded.split(",")[0].strip() or self.client_address[0]

    def _send(self, status, body, content_type="application/json; charset=utf-8", headers=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False)
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/playbook":
            return self._send(200, engine.load_playbook())
        if path == "/api/samples":
            return self._send(200, {p.stem: p.read_text(encoding="utf-8") for p in sorted(SAMPLES.glob("*.txt"))})
        if path == "/api/status":
            return self._send(200, {"claude_available": engine.llm.available(), "model": engine.llm.MODEL,
                                    "claude_daily_limit": CLAUDE_DAILY_LIMIT,
                                    "notebooklm_url": NOTEBOOKLM_URL})
        file = STATIC / ("index.html" if path == "/" else path.lstrip("/"))
        if file.resolve().parent != STATIC.resolve() or not file.is_file():
            return self._send(404, {"error": "Not found"})
        self._send(200, file.read_bytes(), CONTENT_TYPES.get(file.suffix, "application/octet-stream"))

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        if length > MAX_UPLOAD * 2:
            return self._send(413, {"error": "File is larger than 5 MB."})
        try:
            body = self.rfile.read(length) or b"{}"
            if self.path in DOWNLOADS and body.startswith(FORM_FIELD):
                # A plain form post (enctype text/plain: "payload=<json>"): the browser itself saves the
                # answer as a file, which Safari on iPhone does reliably, unlike a file made in the page.
                body = body[len(FORM_FIELD):].rstrip(b"\r\n")
            payload = json.loads(body)
            if self.path == "/api/parse":
                # Upload check only (ADR-0013): read and split; no masking, no LLM, nothing stored,
                # only counts go back.
                text = document_text(payload)
                return self._send(200, {"filename": payload.get("filename", ""), "chars": len(text),
                                        "clauses": len(parser.split_clauses(text))})
            if self.path == "/api/review":
                # A new version from the counterparty is the next round: pass the previous round.
                docs = documents(payload)
                text = "" if docs else document_text(payload)
                filename = payload.get("filename", "")
                if docs and not filename:
                    filename = docs[0]["filename"] + (" + {} annex{}".format(len(docs) - 1, "es" if len(docs) > 2 else "")
                                                      if len(docs) > 1 else "")
                # W3: the main contract must be a contract; W4: a non-NDA gets a warning and no Claude call.
                parser.check_contract(docs[0]["text"] if docs else text)
                is_nda = parser.looks_like_nda(" ".join(d["text"] for d in docs) if docs else text)
                use_claude = payload.get("use_claude")
                if use_claude is None:
                    use_claude = engine.llm.available()
                use_claude = use_claude and is_nda
                limited = use_claude and engine.llm.available() and not claude_limit.allow(self._visitor())
                result = engine.review(text, filename, use_claude=use_claude and not limited,
                                       previous=payload.get("previous"), documents=docs)
                if limited:
                    result["note"] = LIMIT_NOTE
                if not is_nda:
                    result["warning"] = parser.NOT_AN_NDA
                return self._send(200, result)
            if self.path == "/api/export":
                review, decisions = payload["review"], payload.get("decisions", {})
                verdict = payload.get("verdict", "")
                stem = "klauzula-report-round{}".format(int(review.get("round") or 1))
                if payload.get("format") == "md":
                    return self._send(200, report.to_markdown(review, decisions, verdict),
                                      "text/markdown; charset=utf-8",
                                      {"Content-Disposition": 'attachment; filename="{}.md"'.format(stem)})
                return self._send(200, report.to_word_html(review, decisions, verdict), "application/msword",
                                  {"Content-Disposition": 'attachment; filename="{}.doc"'.format(stem)})
            if self.path == "/api/contract":
                # The contract with the accepted edits as a .docx with Word track changes (FR-012, FR-025).
                # The round's files come again (nothing is stored); an uploaded .docx is edited in place.
                docs = documents(payload)
                if docs:
                    for d, f in zip(docs, payload["files"]):
                        d["docx"] = base64.b64decode(f["file_b64"]) if d["filename"].lower().endswith(".docx") else None
                else:
                    docs = [{"filename": payload.get("filename", ""), "text": document_text(payload)}]
                name, body, ctype, not_placed = redline.to_docx(
                    docs, payload["review"], payload.get("decisions", {}), payload.get("style") != "clean")
                return self._send(200, body, ctype, {
                    "Content-Disposition": 'attachment; filename="{}"'.format(name),
                    "X-Not-Placed": json.dumps(["{} — {}".format(*x) for x in not_placed])})
            return self._send(404, {"error": "Not found"})
        except (ValueError, KeyError) as exc:
            return self._send(400, {"error": str(exc)})

    def log_message(self, fmt, *args):
        sys.stderr.write("[klauzula-ai] " + fmt % args + "\n")


if __name__ == "__main__":
    # Locally: only this computer (127.0.0.1). On hosting (Render): HOST=0.0.0.0 accepts visitors.
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", 8000))
    print("Klauzula AI v0.2 → http://{}:{}  (Claude mode: {})".format(
        "localhost" if host == "127.0.0.1" else host, port,
        "on" if engine.llm.available() else "off, rule-based demo"), flush=True)
    ThreadingHTTPServer((host, port), Handler).serve_forever()
