---
title: RAG knowledge base — NotebookLM guide
version: 0.1.7
status: draft
owner: TBD
updated: 2026-11-30
---

# RAG knowledge base — NotebookLM guide

Decision: [ADR-0009](../decisions/0009-rag-notebooklm-and-bm25.md). One source library, two users:

| Who | Where | How it searches |
|-----|-------|-----------------|
| The lawyer asking follow-up questions ("why is this a risk?") | **NotebookLM** notebook | Google's AI answers with citations from the uploaded sources |
| Klauzula AI (every finding) | `app/engine/rag.py` | BM25 keyword search, shows 2–3 verbatim excerpts under each finding ("Legal sources") |

## What is in `sources/`

| File | What it is | Upload to NotebookLM? |
|------|-----------|-----------------------|
| `00_official_links.md` | List of official links (ISAP, EUR-Lex) — where to download full texts | Yes |
| `01_playbook_nda.md` | NDA playbook in readable form: rule → why it matters → legal basis → recommended edit. **Generated** from `app/playbooks/nda_pl.json` | Yes |
| `02_kodeks_cywilny.md` … `08_other_polish_acts.md` | Short excerpts / summaries of KC, UZNK, Directive 2016/943, Rome I, Brussels I bis, GDPR, KPC, KP, Accounting Act — all marked **to verify** | Yes |
| `samples/nda_counterparty_v1.txt` … `v3.txt`, `samples/nda_counterparty_round3.txt`, `samples/nda_pl_*.txt` | Fictional NDAs (copies of `app/samples/`, no real data); `nda_pl_*` are in Polish | Yes |
| Official PDFs from ISAP / EUR-Lex | You download them yourself (step 1) | Yes — **not** committed to the repository |

Rules: **only anonymised or public material** goes to NotebookLM (Google). Never upload a real contract, a client's name or any personal data ([05_legal_compliance.md](../05_legal_compliance.md)).

## Step by step (about 20 minutes, no programming)

### Step 1. Download the official texts (optional but recommended)
1. Open `sources/00_official_links.md` (on GitHub or in any editor).
2. For each Polish act (ISAP link): open the page → download the current wording: **"Tekst ujednolicony"** (unified text; its header still shows the original Dz.U. number) or the latest **"Akty tekstu jednolitego"** (t.j.) → click the **PDF** icon → save.
   - Check: press Cmd+F in the PDF and search a word from the act (e.g. `tajemnic` in UZNK). If nothing is found, the PDF is a scan without text — NotebookLM cannot read it; download another version.
3. For each EU act (EUR-Lex link): choose language **PL** or **EN** → click **PDF** → save.
4. Put the PDFs in one folder on your computer (e.g. `Downloads/klauzula-sources`). Do not add them to git.

### Step 2. Create the notebook
1. Go to https://notebooklm.google.com and sign in with your Google account.
2. Click **Create new** (new notebook).
3. Rename it (click the title at the top): **Klauzula AI — NDA knowledge base (Poland)**.

### Step 3. Upload the sources
1. In the **Sources** panel click **+ Add** → **Upload file** (or drag files in).
2. Select all `.md` files from `docs/rag/sources/` and the seven `.txt` files from `docs/rag/sources/samples/`.
   - If NotebookLM does not accept `.md`, open the file, copy all text and use **Copied text** instead (paste, then name the source after the file).
3. Add the PDFs from step 1.
4. Wait until every source shows as ready (no spinner). Check: 9 Markdown + 7 samples + your PDFs.

### Step 4. Paste the instructions (prompt `notebooklm-v4`)
1. In the **Chat** panel click the settings icon (**Configure chat** / "Customize").
2. Choose **Custom** (own conversational style / role).
3. Copy the text of **notebooklm-v4** (the current version) from [04_ai_prompts.md](../04_ai_prompts.md) (the block between the lines "--- start ---" and "--- end ---") and paste it. Save.
4. If the field is too short, paste ROLE and RULES first; CLAUSE CHECK and ANSWER FORMAT are the next most important parts.

### Step 5. Test it
1. Ask the questions from [test-questions.md](test-questions.md) one by one (Q1–Q20).
2. For each answer note: correct / partly / wrong, and whether it cited a source. Fill in the results table there.
3. "Trap" questions must get the answer "not in the sources" — if NotebookLM invents an answer, note it.

### Step 6. Share by link
1. Click **Share** (top right).
2. Under **Link settings / General access** choose **Anyone with the link** (viewer). If your Google account is a school / work account and this option is missing, add the reviewers' e-mails as **Viewer** instead.
3. Copy the link and add it to `README.md` (section "RAG knowledge base") — this is the only change needed in the repository.

## When the sources change
- Playbook changed (`app/playbooks/nda_pl.json`) → run `python3 app/build_rag_sources.py` → `01_playbook_nda.md` is regenerated; the autotests check it is in sync.
- Any file in `sources/` changed → in NotebookLM delete the old source and upload the new one (NotebookLM does not update files by itself).
- Klauzula AI picks up changes automatically after restart / the next deploy on Render.
