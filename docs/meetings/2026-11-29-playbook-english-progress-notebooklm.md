# 2026-11-29 — Small improvements: Playbook in English, analysis progress, NotebookLM buttons

- Participants: project author, Claude (technical writer)
- Goal: three small improvements to the product before release 0.8.0: the Playbook tab fully in English, a visible progress of the analysis, a way for the lawyer to ask NotebookLM about a Red flag / Review.

## Result
All changes are on the public demo https://klauzula-ai.onrender.com (last merge `ebb17dd`, checked on 2026-11-30); not released yet, part of the coming 0.8.0.

| # | Author's request | Change | Commit / merge | Requirement / docs |
|---|---|---|---|---|
| 1 | Everything in the product's Playbook in English | Polish terms in the shown fields replaced: "kara umowna" → Contractual penalty, RODO → GDPR, radca prawny → Polish attorney-at-law, KC / KPC / UZNK / KP → Civil Code / Code of Civil Procedure / Act on Combating Unfair Competition / Labour Code, Warszawa → Warsaw; also the NDA-06 finding note. **Kept in Polish:** `heading.pl` (titles of new clauses in Polish contracts) and PL search keywords — the engine needs them | `6075cc2` / merge `06d8970` | playbook 0.6.0 → **0.6.1** (`nda_pl.json`, `06_playbook/nda.md`), RAG source `01_playbook_nda.md` regenerated |
| 2 | A progress indicator while the file is analysed ("a circle with % or a snake") | Spinner while a file is checked; after **Start analysis** — a ring with an **estimated** %, the stage ("Reading and masking names…" → "Checking against the playbook…" / "Claude is checking…" → "Preparing the report…") and seconds; bar on the "Analysing… N%" button; green 100% when the report is ready. The % is estimated from the last runs in the browser (default 45 s Claude / 3 s rule-based), stops at 95% until the answer arrives. Server unchanged | `5b53246` / merge `eb5d11f` | `08_design.md` 0.4.0 → **0.5.0** |
| 3 | A button that sends the lawyer to NotebookLM when in doubt — on each card or one for all | **Both:** "Ask NotebookLM ↗" on every Red flag / Review card copies a ready question and opens the shared notebook (the lawyer pastes it, ⌘V); "Open NotebookLM ↗" above the report and on the Playbook tab. Link from the new setting `NOTEBOOKLM_URL` (`render.yaml`, `/api/status`); buttons hidden without it | `b3a9353` / merge `ebb17dd` | **FR-026**, **US-012**; `01_requirements.md` → 0.11.0, `02_user_stories.md` → 0.5.0, `03_architecture.md` → 0.13.0, `05_legal_compliance.md` → 0.4.3, `08_design.md` → 0.6.0 |

Autotests: 55, all pass (one flaky failure on the first run, not reproduced in 4 runs).

## Verification
| # | Where | How | Result |
|---|---|---|---|
| 1 | Local | Playbook tab: no Polish words in the shown text | ✅ |
| 2 | Local | Progress ring with an artificially slowed answer: 0% → 61% → 100%, stages change, report opens; no console errors | ✅ |
| 3 | Local | Sample NDA: 8 "Ask NotebookLM" buttons (6 Red flag + 2 Review), none on OK cards; question copied; header and Playbook buttons shown | ✅ |
| 4 | Render | `/api/status` returns `notebooklm_url`; playbook 0.6.1 served; new `app.js` served | ✅ 2026-11-30 |
| 5 | Render | Progress ring in real Claude mode (real time of a review) | ⬜ not run |
| 6 | Render | "Ask NotebookLM" → paste → answer of the notebook | ⬜ not run |
| 7 | Dark mode | Ring and buttons | ⬜ not checked |

## Key takeaways
- The server sends one answer to `/api/review`, so a true % is impossible without streaming stages; in Claude mode one long model call stays an estimate anyway. An honest estimate (stops at 95%, learns from the last runs) is enough for the demo.
- NotebookLM cannot take a question in the link — so the button copies the question and opens the notebook.
- Masking hides people's names and identifiers but **not company names** — a contract quote must not go to NotebookLM (Google).

## Decisions
- Playbook: shown fields in English; Polish `heading.pl` and PL keywords stay because the engine uses them for Polish contracts.
- Progress: estimated ring, no server changes (option "real progress from the server" rejected as too heavy for the demo).
- NotebookLM: both buttons (per card + general). The copied question has **no contract text** — only rule, topic, level, clause number and playbook position (author's choice, in line with `05_legal_compliance.md`).
- The notebook link is not a secret: kept in `render.yaml`; Render picked it up without the dashboard.

## Tasks
- [ ] In the notebook's sharing settings turn off "Allow copying" (docs say viewer only) — author — any time
- [ ] Run a real contract in Claude mode on the demo: progress ring timing, "Ask NotebookLM" → answer with sources — author — before the demo
- [ ] Re-upload `docs/rag/sources/01_playbook_nda.md` (playbook 0.6.1) to NotebookLM — author — before the demo
- [ ] Check the ring and buttons in dark mode — Claude — next session
- [ ] Progress ring also for "Try the sample NDA" and "Paste text" — Claude — if needed
- [ ] Release 0.8.0, git tag `v0.8.0` — author + Claude — next session
- [ ] Delete merged branches (`fix/playbook-english`, `feat/analysis-progress`, `feat/ask-notebooklm` and older) — author — any time
