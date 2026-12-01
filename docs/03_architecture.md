---
title: Architecture and process
version: 0.14.0
status: draft
owner: TBD
updated: 2026-12-01
---

# Architecture and process

## 1. Business process: as is today (AS-IS)

![AS-IS: contract approval today — three lanes: business, lawyer, counterparty](diagrams/as-is.svg)

Diagram source: [`diagrams/as-is.svg`](diagrams/as-is.svg). Each role has its own horizontal lane; a role's step is drawn in its lane.

| Role | What it does |
|------|--------------|
| Business (sales / procurement) | Receives the contract, writes to the lawyer, sends edits to the counterparty, forwards the new version to the lawyer, signs |
| Lawyer | Waits in a queue, reads the whole text and checks it against the playbook from memory, edits in Word |
| Counterparty | Accepts the edits or sends a new version with Word track changes |

Bottlenecks:
- **Queue to the lawyer — about 2 days per round of edits.** The counterparty's new version arrives through the business and joins the queue again.
- **Manual playbook check from memory** — on every version the lawyer re-reads the whole text.

The counterparty's changes are visible in Word track changes, so there is no manual search for changes between versions in the process.

## 2. Business process: with the Product (TO-BE)

![TO-BE: contract approval with the Product — four lanes: business, lawyer, Product, counterparty](diagrams/to-be.svg)

Diagram source: [`diagrams/to-be.svg`](diagrams/to-be.svg). Built like AS-IS: each role has its own horizontal lane.

| Role | What it does |
|------|--------------|
| Business (sales / procurement) | Receives the contract, assigns a task to the lawyer, sends edits to the counterparty, forwards the new version to the lawyer, signs |
| Lawyer | Uploads the file to the Product, reviews the report; if there are red flags — edits the contract, if not — the contract goes to signing |
| Product | Masks identifiers, analyses the contract against the playbook and Polish legislation, generates a report for the lawyer |
| Counterparty | Accepts the edits or sends a new version with Word track changes |

What changes compared with AS-IS:

| Step | AS-IS | TO-BE |
|------|-------|-------|
| Contract intake | E-mail to the lawyer → queue ~2 days per round | The business assigns a task to the lawyer, the lawyer uploads the file to the Product straight away |
| Playbook check | The lawyer reads the whole text and checks from memory | The Product analyses the contract and generates a report, **the lawyer reviews the report** |
| Personal data | — | The Product masks names, e-mail, phone, PESEL, NIP, KRS, IBAN |
| Decision on the contract | The lawyer edits in Word from memory, the business sends the edits to the counterparty | No red flags — straight to signing. Red flags — the lawyer edits the contract, the business sends the edits to the counterparty |
| New version | The business forwards it, queue again, the lawyer re-checks the whole text | The business forwards it, the lawyer uploads the new version to the Product for review |

Scenario:
1. The business receives the contract from the counterparty and assigns a task to the lawyer.
2. The lawyer uploads the file to the Product.
3. The Product masks identifiers, analyses the contract against the playbook and Polish legislation and generates a report.
4. The lawyer reviews the report: are there red flags?
   - **No** → the contract goes to signing.
   - **Yes** → the lawyer edits the contract, the business sends the edits to the counterparty.
5. The counterparty agrees → signing. Disagrees → sends a new version with Word track changes, the business forwards it to the lawyer, and the process repeats from step 2.

The lawyer makes the decision at every step (human-in-the-loop): the Product prepares the report, the lawyer reviews it and decides whether to edit the contract.

How the TO-BE steps are implemented in prototype v0.2 ([ADR-0007](decisions/0007-scope-v0-2-to-be-process.md)):

| TO-BE step | Feature | v0.2 screen | Limitation |
|------------|---------|-------------|------------|
| The lawyer uploads the file to the Product | F1 | Review → Upload (round 1) | — |
| Masks identifiers, including names | F2 | Summary "Masked before analysis" | Names — by marker words, in the signature block and next to job titles; repeats, initials and grammatical cases get the same placeholder; a name outside these places is not found |
| Analyses against the playbook and Polish legislation | F3 | Finding cards with a "Polish law · to verify" block | A reference to a provision behind a playbook rule, not an analysis of mandatory norms; provisions not verified by a lawyer |
| Generates report → the lawyer reviews the report | F4 | Contract sheet + cards, report export | Track changes in .docx — no |
| Any red flags? | F4 | "Your decision" block: "ready for signing" / "send edits" | The Product only counts flags, the lawyer decides |
| New version — back to review | F5 | "Upload new version" → Round 2 with a "Since round 1" block | Track changes from .docx are read as accepted |

Closed v0.1 divergences: name masking (partly), Polish legal provisions, the lawyer's decision step; the separate Compare tab was removed — comparison became part of the round and uses the findings of the same mode (rules or Claude).

## 3. v0.2 components

| Component | File | Technology | What it does |
|-----------|------|------------|--------------|
| Frontend | `app/static/` | HTML + CSS + JS, no frameworks | 2 tabs: Review contract (rounds, lawyer's decision), Playbook |
| Backend | `app/server.py` | Python 3.9+ standard library (`http.server`) | REST API, no external packages |
| Parser | `app/engine/parser.py` | `zipfile` + XML | DOCX/TXT → clauses |
| Masking | `app/engine/masking.py` | regular expressions | Names (markers, signature block, job titles; one placeholder per person), e-mail, phone, PESEL, NIP, KRS, IBAN → placeholders |
| Review (demo) | `app/engine/rules.py` | regular-expression rules | 10 NDA rules, deterministic |
| Review (AI, ADR-0010) | `app/engine/llm.py` | Claude API (`anthropic` SDK), `claude-sonnet-5-5`, effort `low`, structured output | Reads clauses by meaning, not by keywords. The same playbook (without `keywords`), instructions from `skills/nda-review/SKILL.md`. System prompt is prompt-cached; findings for an identical masked contract are kept in memory (up to 200, lost on restart) — a repeated review makes no API call. Model and effort: `AI_LAWYER_MODEL`, `AI_LAWYER_EFFORT` |
| Legal provisions | `app/engine/__init__.py` | — | Adds `legal_basis` from the playbook to each finding (not from the model's answer) |
| Legal sources (RAG, ADR-0009) | `app/engine/rag.py` | BM25 keyword search, standard library | Indexes `docs/rag/sources/*.md` (one passage per `##` section) at the first request; for each finding returns 2–3 verbatim law excerpts with source name, section and official link (`sources`). Query = rule topic + EN/PL keywords + `legal_basis` |
| Source library | `docs/rag/sources/` | Markdown + fictional samples | The same files are uploaded to the NotebookLM notebook ([rag/README.md](rag/README.md)); `01_playbook_nda.md` is generated by `app/build_rag_sources.py` |
| Knowledge base for the lawyer | NotebookLM (Google, outside the product) | — | Follow-up questions with citations; no API, not called from code; prompt `notebooklm-v4` |
| Rounds | `app/engine/compare.py`, `app/engine/rounds.py` | `difflib` | Clause-level diff + risk changes between the findings of the previous and the new round; status of the edits we asked for, rejected edits remembered (FR-027) |
| Report | `app/engine/report.py` | HTML for Word, Markdown | Lawyer's decision, changes since the previous round, edits for the business, legal provisions |
| Playbook | `app/playbooks/nda_pl.json` 0.5.0 | JSON | Company rules for **mutual NDAs only** (ADR-0011), `our_company` — the party we review for (ADR-0012), + `legal_basis`, `why`, `keywords` (EN / PL) |
| Storage | — | — | v0.2 stores nothing: the previous round lives in the browser and is passed in the request |

Decision on the stack: [ADR-0004](decisions/0004-prototype-stack.md).

## 4. Data flow (v0.2)

```mermaid
sequenceDiagram
    participant U as Lawyer (browser)
    participant S as server.py
    participant M as masking
    participant R as rules / llm
    participant C as Claude API (opt.)
    loop each chosen file (contract + annexes, ADR-0013)
        U->>S: POST /api/parse (file)
        S-->>U: clause count or error (nothing stored)
    end
    U->>U: lawyer clicks "Start analysis"
    U->>S: POST /api/review (round 1: files[] or text)
    S->>M: mask names and identifiers
    M-->>S: text with placeholders [NAME_1], [EMAIL_1]…
    S->>S: parser: text → clauses (annex n → refs A<n>.x)
    alt Claude mode (key present)
        S->>C: clauses + playbook + SKILL.md
        C-->>S: JSON findings
    else Demo mode
        S->>R: rules.check(clauses, playbook)
    end
    S->>S: legal provisions (legal_basis) from the playbook
    S->>S: rag.py: BM25 over docs/rag/sources → 2–3 verbatim excerpts per finding (sources)
    S-->>U: report: clauses, findings, counters (nothing is stored)
    U->>U: lawyer: Accept / Reject edits, "Any red flags?"
    U->>S: POST /api/export (report, decisions, verdict)
    S-->>U: klauzula-report-roundN.doc / .md
    U->>S: POST /api/review (new version + previous round)
    S-->>U: round 2 report + changes + risk_changes
```

### 4.1 Legal sources (RAG, v0.2 + ADR-0009)

```mermaid
flowchart LR
    PB[nda_pl.json<br>rules, keywords EN/PL] -->|build_rag_sources.py| LIB[docs/rag/sources/<br>playbook + law excerpts + samples]
    ISAP[ISAP / EUR-Lex<br>official PDFs] -.->|the user downloads| NLM
    LIB -->|manual upload| NLM[NotebookLM notebook<br>prompt notebooklm-v4]
    LIB -->|indexed at first request| BM[rag.py BM25 index]
    F[finding NDA-xx] -->|topic + keywords + legal_basis| BM
    BM -->|2–3 verbatim excerpts| UI[Legal sources block<br>under the finding]
    L[Lawyer] -->|follow-up questions| NLM
```

Only the anonymised library goes to NotebookLM (Google); the contract under review never leaves the server — the BM25 search runs locally.

## 5. API

| Method | Path | Input | Output |
|--------|------|-------|--------|
| GET | `/api/status` | — | whether Claude mode is available, model, daily Claude limit per visitor, `notebooklm_url` (shared notebook; empty → NotebookLM buttons hidden) |
| GET | `/api/playbook` | — | playbook JSON with `legal_basis` |
| GET | `/api/samples` | — | anonymised NDA samples |
| POST | `/api/parse` | `file_b64` + `filename` | `filename`, `chars`, `clauses` (count only; no masking, no LLM, nothing stored — [ADR-0013](decisions/0013-multi-file-upload-explicit-start.md)); 400 with a reason |
| POST | `/api/review` | `files` = `[{file_b64, filename}]` (main contract first, up to 10, 5 MB in total) or `text` or `file_b64` + `filename`; optionally `previous` = `{round, clauses, findings, decisions, observations, rejected_history}` | `round`, clauses, findings with `legal_basis` and `sources` (`[{source, section, text, url, file, score}]`), counters, `red_flags`, what was masked, `files`, `observations` (`[{clause_ref, quote, note, source}]` — outside the playbook, FR-024); findings carry `edit_type`, `clause_title` (new clause title; its numbered heading is the first line of `suggested_edit`, `app/engine/new_clause.py`), `note_for_counterparty`, `edit_warning`; each clause has `file`, annex clauses `ref` = `A<n>.x`; with `previous` — `changes`, `risk_changes`, `requested` (`[{rule_id, topic, clause_ref, edit_type, edit, status, level_now, round}]`), `rejected_history` (`{rule_id: round}`); findings may carry `rejected_in_round`, `requested_in_round`, `requested_status`, `requested_edit` |
| POST | `/api/export` | `review`, `decisions` (`{rule_id or OBS-<n>: {decision, edit}}`; `OBS-<n>` — the lawyer's wording for observation n, 1-based), `verdict` (`sign` / `edits`), `format` (doc/md) | report file |
| POST | `/api/contract` | the round's source again (`files` or `text` + `filename`, as for `/api/review`), `review`, `decisions`, `style` (`tracked` / `clean`) | contract with the accepted edits: .docx with Word track changes by "Alpha Logistics" (`redline.TRACK_AUTHOR`) or clean; .zip for several files; header `X-Not-Placed` — edits that could not be placed. The files are masked and split again only to align the clauses; edits are placed on the original text, only the words that differ are marked, paragraph by paragraph (`redline._minimal`) (an uploaded .docx is edited in place, formatting kept) and placeholders in edits are restored. Nothing is stored (`app/engine/redline.py`, `app/engine/docx_track.py`, FR-012, FR-025) |

`/api/compare` was removed in v0.2: comparison is part of `/api/review` with `previous`.

## 6. Deployment (public demo)

| What | Locally | Public demo |
|------|---------|-------------|
| Where | Author's laptop | Render Web Service, free plan, region Frankfurt (EU) |
| Start | `python3 app/server.py` | The same command, from `render.yaml` |
| Address | `127.0.0.1:8000` (this computer only) | `HOST=0.0.0.0`, port from `PORT`; permanent link `*.onrender.com` |
| Python | 3.9+ | 3.12 (`PYTHON_VERSION` in `render.yaml`) |
| Updates | — | Automatic on every `git push` to `main` |
| Health check | — | `GET /api/status` |
| Claude mode | Optional (key) | Ready (ADR-0010): `pip install -r requirements.txt` at build; on when `ANTHROPIC_API_KEY` is set in the Render dashboard (secret, not in git). Up to 15 Claude reviews per visitor (IP) per day (`AI_LAWYER_CLAUDE_DAILY_LIMIT`, `app/engine/limits.py`), then the rule-based check with a note |
| NotebookLM link | Optional | `NOTEBOOKLM_URL` in `render.yaml` (public link, not a secret; https only) → `/api/status` → "Ask NotebookLM ↗" on Red flag / Review cards (copies a question without contract text, opens the notebook) and "Open NotebookLM ↗" (FR-026) |
| Data | Nothing stored | Nothing stored; Render keeps only access logs |
| Source library | `docs/rag/sources/` read from the repository | The same: Render deploys the whole repository, so `docs/rag/sources/` is on the server; if the folder is missing, findings simply have no sources |

The free instance sleeps after ~15 minutes without visitors; the first open takes 30–60 s. Decision: [ADR-0008](decisions/0008-demo-hosting-render.md).

## Related decisions
- [ADR-0003](decisions/0003-mvp-contract-type-nda.md) — contract type NDA
- [ADR-0004](decisions/0004-prototype-stack.md) — prototype stack
- [ADR-0007](decisions/0007-scope-v0-2-to-be-process.md) — v0.2 scope per the TO-BE process
- [ADR-0008](decisions/0008-demo-hosting-render.md) — public demo on Render (Frankfurt)
- [ADR-0009](decisions/0009-rag-notebooklm-and-bm25.md) — RAG: NotebookLM + built-in BM25 search
- [ADR-0010](decisions/0010-claude-mode-sonnet-low-effort-cache.md) — Claude mode: Sonnet 5.5 at effort `low` + result and prompt caching
- [ADR-0011](decisions/0011-scope-mutual-nda-only.md) — scope: mutual NDAs only
- [ADR-0012](decisions/0012-our-company-in-playbook.md) — our company is defined in the playbook
