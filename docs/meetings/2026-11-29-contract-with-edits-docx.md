# 2026-11-29 — Editable observations and the contract as .docx with track changes

- Participants: project author, Claude (technical writer)
- Goal: let the lawyer finish the work inside Klauzula AI — edit any point of the review, then download the contract with all accepted edits as a Word file the counterparty can accept or reject change by change.

## Result
All changes are on the public demo https://klauzula-ai.onrender.com (merge `7c6d1f1`); not released yet — part of the coming 0.8.0.

| # | Change | Commit | Requirement |
|---|--------|--------|-------------|
| 1 | **Editable observations outside the playbook**: the quoted text is an editable field with "Accept edit" / "Copy"; an accepted wording goes into "Edits to send to the counterparty" in the report (decisions key `OBS-<n>`) | `69f7fce` | FR-024 clarified |
| 2 | **Contract with the accepted edits as .docx with real Word track changes** (`w:ins` / `w:del`), author **"Alpha Logistics"**; buttons "Download .docx · track changes" / "Clean .docx"; an uploaded .docx is edited in place and keeps its formatting; pasted text / .txt becomes a plain .docx; several files → .zip | `306c397` | FR-012 done, FR-025 new |
| 3 | **Fix after the author's check on a real NDA**: the new clause "8. Duration of Confidentiality" was added after the signatures and stamps, as plain text. Now it goes after the last clause, before the signature block, with the heading style of the other clauses (`Heading 1`) | `7ad3cce` | FR-025 clarified |

Documents: `01_requirements.md` 0.6.0 → 0.9.1, `03_architecture.md` 0.9.1 → 0.11.0 (`POST /api/contract`, `/api/export` with `OBS-<n>`), `CHANGELOG.md` (Unreleased). Code: new `app/engine/redline.py`, `app/engine/docx_track.py` (standard library only, ADR-0004). Autotests: 41 → 46, all pass.

## How the download works
1. The review works on masked text; the browser keeps the round's files and sends them again on download — the server stores nothing.
2. The server masks and splits them exactly as in the review, so every finding's clause and quote can be found in the **original** text; placeholders in edits (`[NAME_1]` …) get the real text back.
3. Each accepted edit becomes a revision: the quote is replaced inside its clause; `delete` removes the clause with its heading; a missing clause goes before the signature block; an edit for a clause without a quote is added at its end.
4. Edits that cannot be placed (quote not found, overlapping edits) are shown under the buttons — "add by hand in Word".

## Verification
| # | Where | How | Result |
|---|-------|-----|--------|
| 1 | Local | 46 autotests, incl. a .docx with `mc:Ignorable` namespaces, Heading 1 + signature block | ✅ |
| 2 | Local browser | Sample NDA → accept edits → download tracked / clean | ✅ edits placed, real names restored |
| 3 | Local | .docx made by macOS `textutil` → tracked and clean | ✅ edited in place; clean text correct |
| 4 | Local | Author's real NDA (kept in `data/private/`, not in git) with the clause 8 the model drafted | ✅ clause 8 after clause 7, before "IN WITNESS WHEREOF", Heading 1 |
| 5 | Render | API: round → `/api/contract` | ✅ .docx, revisions by "Alpha Logistics"; fix live at 18:05 |
| 6 | Microsoft Word | Visual check by Claude | ⬜ not possible — no Screen Recording permission for computer use |

## Key takeaways
- Real track changes are possible without extra libraries: a .docx is a zip with XML; runs are split at the edges of an edit and wrapped in `w:del` / `w:ins`.
- Editing the uploaded file in place matters to lawyers: the counterparty sees its own document with our revisions, not a re-typed copy.
- "End of the text" is not "end of the contract": signature blocks and stamps follow the last clause, so new clauses need an explicit place before them. Found only on a real document — test on real templates, not only on our samples.
- The intermediate "marked .doc" (HTML with colours) was dropped once the real .docx worked.

## Decisions
- Author of the revisions: **"Alpha Logistics"** (author's choice). Note: the playbook names our company "Alfa Logistics sp. z o.o." — to align.
- One button for the contract with revisions, one for a clean copy; the HTML report stays as it is.
- Workflow kept: branch → commits → local `git merge --no-ff` into `main` → push (Render deploys in ~1–2 min).

## Tasks
- [ ] Open a contract downloaded from the demo in Claude mode in Word and check the revisions and clause 8 — author — before the demo
- [ ] Align the company name: "Alpha Logistics" (revisions) vs "Alfa Logistics sp. z o.o." (playbook) — author — before release 0.8.0
- [ ] Release 0.8.0, git tag `v0.8.0` — author + Claude — next session
- [ ] Run prompt-v4 on the test set of contracts — Claude — next session
- [ ] Decide NFR-002 (Claude API processing region) — group — before the pilot
- [ ] Optional: .docx with text boxes is rebuilt from text without formatting — improve if real contracts need it — Claude — after 0.8.0
- [ ] Delete merged branches (`feat/docx-track-changes`, `fix/new-clause-before-signatures` and older) — author — any time
