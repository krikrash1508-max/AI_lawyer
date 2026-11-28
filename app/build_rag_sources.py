"""Regenerate the playbook file of the RAG source library from the JSON playbook.

Run after changing app/playbooks/nda_pl.json:  python3 app/build_rag_sources.py
Then re-upload docs/rag/sources/01_playbook_nda.md to NotebookLM (docs/rag/README.md).
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import engine  # noqa: E402
from engine import rag  # noqa: E402

if __name__ == "__main__":
    out = rag.SOURCES_DIR / "01_playbook_nda.md"
    out.write_text(rag.playbook_markdown(engine.load_playbook(), date.today().isoformat()), encoding="utf-8")
    print("Written", out.relative_to(rag.ROOT))
