---
title: Requirements and specification v0.2
version: 0.12.0
status: draft
owner: TBD
updated: 2026-12-01
---

# Requirements and specification v0.2

Product: **Klauzula AI** ([ADR-0006](decisions/0006-product-name-klauzula-ai.md), proposed).
Contract type for the MVP: **NDA** ([ADR-0003](decisions/0003-mvp-contract-type-nda.md), proposed), **mutual NDAs only** ([ADR-0011](decisions/0011-scope-mutual-nda-only.md), accepted).
User: in-house lawyer at a mid-sized Polish company ([ADR-0002](decisions/0002-positioning-poland-in-house.md)); report recipient — the business (sales / procurement).
Process: TO-BE from [03_architecture.md](03_architecture.md), section 2. v0.2 scope: [ADR-0007](decisions/0007-scope-v0-2-to-be-process.md).

> **0.3.0:** the specification was rebuilt around the TO-BE steps. F4 "Edits" and F5 "Comparison and report" were replaced by F4 "Report and lawyer's decision" and F5 "New version — new round"; F3 gained references to Polish legal provisions; FR-004 (names) is partly implemented.

## 1. Five features — by TO-BE process step

| # | Feature | TO-BE step | What it does | Value for the lawyer | Status in v0.2 |
|---|---------|------------|--------------|----------------------|----------------|
| F1 | Upload and parsing | The lawyer uploads the file to the Product | DOCX / TXT / pasted text → clauses (§) with numbers and headings | No need to copy text by hand | ✅ |
| F2 | Identifier masking | Masks identifiers | Names, e-mail, phone, PESEL, NIP, KRS, IBAN → placeholders before analysis | Removes the main objection (81% worry about data) | ✅ Names by marker words, in the signature block and next to job titles; repeats, initials and grammatical cases get the same placeholder; without a marker, job title and outside the signature block — not caught |
| F3 | Review against the playbook and Polish legislation | Analyses the contract | Each rule → OK / Review / Red flag, clause quote, explanation, **Polish / EU legal provision** | Red flags visible in seconds; shows which provision a rule rests on | ✅ rules; 🟡 provisions — examples, not verified; 🟡 Claude mode not tested |
| F4 | Report and lawyer's decision | Generates report → Reviews report → "Any red flags?" | Playbook edit is editable, Accept / Reject; the lawyer chooses "to signing" or "send edits"; report for Word / Markdown with a list of edits for the business | The decision stays with the lawyer; the business gets a ready list of edits | ✅ (track changes in DOCX — no) |
| F5 | New version — new round | New version — back to review | The new version is reviewed like the first, + what changed since the previous round and which risks appeared / went away | No need to re-read the whole text; a new risk is visible in one line | ✅ |

**Not** included in v0.2: one-way NDAs (reviewed as if mutual; not detected — ADR-0011), login, server-side storage of round history, playbook editor, Word add-in, other contract types, Polish interface, analysis of mandatory Polish-law norms outside the playbook, sending edits from the product (e-mail, Teams).

## 2. Functional requirements

| ID | Requirement | Feature | Priority | Status |
|----|-------------|---------|----------|--------|
| FR-001 | Upload .docx and .txt up to 5 MB, paste text. **0.5.0:** several files at once — see FR-021 | F1 | Must | ✅ |
| FR-021 | Upload a contract as several files at once (main contract + annexes): up to 10 files, 5 MB in total; each file gets a status *Checking* → *Uploaded · N clauses* / *Error: reason*; a file can be removed or made the main contract; all files are reviewed as **one contract** in one round, annex clauses numbered `A1.3` ([ADR-0013](decisions/0013-multi-file-upload-explicit-start.md)) | F1 | Must | ✅ |
| FR-022 | Analysis of uploaded files starts only when the lawyer clicks **Start analysis**; the button is inactive while a file is being checked or none is uploaded; files with errors are skipped. Same for a new version (round 2+). Pasted text and the sample start from their own button ([ADR-0013](decisions/0013-multi-file-upload-explicit-start.md)) | F1 | Must | ✅ |
| FR-002 | Split into clauses by numbering "1.", "1)", "§ 1"; without numbering — by paragraphs | F1 | Must | ✅ |
| FR-003 | Mask e-mail, phone numbers, PESEL, NIP, KRS, IBAN before the text is sent to the LLM | F2 | Must | ✅ |
| FR-004 | Mask names of natural persons | F2 | **Must** (was Should: names are in the TO-BE diagram) | 🟡 by marker words, in the signature block and next to job titles; repeats, initials and grammatical cases get the same placeholder (sample `nda_counterparty_v3.txt`); a name outside these places — no |
| FR-004a | Mask addresses of natural persons | F2 | Should | ⬜ |
| FR-005 | One finding per playbook rule: level, clause, exact quote, explanation | F3 | Must | ✅ |
| FR-006 | Highlight the clause in the contract text when a finding is clicked | F3 | Should | ✅ |
| FR-007 | A missing clause is marked "missing" | F3 | Must | ✅ |
| FR-014 | Each playbook rule and each finding carries a reference to a Polish / EU legal provision (KC, KPC, UZNK, RODO, Rome I, Brussels I bis) marked "to verify" | F3 | Must | ✅ (references are examples, to be checked by a radca prawny) |
| FR-018 | Each finding shows a "Legal sources" block: 2–3 verbatim excerpts from the source library `docs/rag/sources/` (source name, section, official link), found by built-in BM25 search with EN / PL keywords ([ADR-0009](decisions/0009-rag-notebooklm-and-bm25.md)); the report lists them | F3 | Should | ✅ excerpts — examples, to verify |
| FR-019 | RAG knowledge base in NotebookLM over the same library, shared by link; prompt `notebooklm-v4`; 20 test questions | F3 | Must (course assignment) | 🟡 guide and sources ready; the notebook is created by hand ([rag/README.md](rag/README.md)) |
| FR-008 | The edit is editable; Accept / Reject / Copy buttons | F4 | Must | ✅ |
| FR-023 | In Claude mode the edit is drafted over the counterparty's own sentence (minimum change, **only the contract's own defined terms** — an edit with a term the contract does not use is flagged), with an edit type (fill in / amend / add clause / delete) and a one-sentence note for the counterparty; the server flags edits outside the playbook's numbers (NDA-03 2–5 years, NDA-06 ≤ PLN 100,000) or with a blank. Rule-based mode shows the playbook wording, labelled as such (prompt-v3 → v4, [04_ai_prompts.md](04_ai_prompts.md)) | F4 | Should | 🟡 implemented; not run on the test set |
| FR-024 | Observations outside the playbook: gaps left in the template that no rule is about (term of the Agreement, Purpose, dates, `[●]`, `_____`) and, in Claude mode, other points (missing annexes, inconsistent names) are listed for the lawyer without a level and without an edit from the Product; such gaps are never filled by the Product. The lawyer can edit the quoted text right in the observation card and accept it — the wording then goes into "Edits to send to the counterparty" in the report. A rule deals only with its own subject (e.g. NDA-03 — survival of confidentiality, not the Agreement's term) (prompt-v4) **0.11.1:** "Accept edit" works with or without a change; text accepted as it is ("Accepted as it is") is recorded in the report but not sent to the counterparty (0.11.2); a cleared field = "Accept deletion" (the quoted text is deleted in the .docx); an instruction to the AI inside the contract is always reported as the first observation (prompt-v4.3). | F3 | Must | ✅ gaps — both modes; other points — Claude mode, not run on the test set |
| FR-015 | "Any red flags?" decision block: number of red flags, accepted edits and flags without an edit; two buttons — "ready for signing" / "send edits to the counterparty". The Product does not decide on its own | F4 | Must | ✅ |
| FR-011 | Report export: lawyer's decision, summary, legal provisions, decision table; with "send edits" — an "Edits to send to the counterparty" section for the business. Word (.doc), Markdown | F4 | Must | ✅ |
| FR-012 | Export edits as track changes in .docx: real Word revisions (`w:ins` / `w:del`), author "Alpha Logistics"; an uploaded .docx is edited in place and keeps its formatting; pasted text / .txt becomes a plain .docx | F4 | Should | ✅ (via FR-025) |
| FR-025 | Download the contract with the accepted edits (findings and observations) applied to the original, unmasked text: .docx "with track changes" (FR-012) or "clean"; a contract with annexes — a .zip with one .docx per file. A quote is replaced in its clause, with revisions only on the words that differ, paragraph by paragraph — a paragraph end is never deleted inside an edit (a new list item becomes its own paragraph, formatted like the other items; a renumbered item changes only its letter); "delete" removes the clause with its heading; a missing clause goes after the last clause of the main contract, before the signature block ("IN WITNESS WHEREOF…", "Signed for and on behalf of", "Podpisy Stron", "Executed as…"), and always starts with a heading "<number> <title>" in the contract's style ("8. Personal Data", "§ 8. DANE OSOBOWE"): numbered after the last clause, several new clauses one after another, a numbered signature clause moves down; the title is the model's `clause_title` or the playbook rule's `heading` in the contract's language; the heading is visible and editable on the card; edits that cannot be placed are shown under the buttons | F4 | Must | ✅ |
| FR-026 | Follow-up questions in NotebookLM: every Red flag / Review card has "Ask NotebookLM ↗" — it copies a ready question (rule, topic, level, clause number or "no such clause", playbook position; **no contract text**) and opens the shared notebook in a new tab, where the lawyer pastes it; "Open NotebookLM ↗" above the report and on the Playbook tab opens the notebook for free questions. The link is the `NOTEBOOKLM_URL` setting (https only); without it the buttons are hidden | F3 | Should | ✅ |
| FR-016 | Upload a new version from the report screen as the next round (Round 2, 3…) | F5 | Must | ✅ |
| FR-009 | Clause changes since the previous round: added / removed / modified, word-level diff directly in the contract text | F5 | Must | ✅ |
| FR-010 | Risk changes since the previous round (New risk / Improved) — from the findings of the same mode (rules or Claude) | F5 | Must | ✅ |
| FR-017 | Read track changes from .docx as revisions (who changed what) | F5 | Should | ⬜ currently read as "all changes accepted" |
| FR-013 | Work without an LLM (rule-based mode) for demo and tests | F3 | Must | ✅ |
| FR-027 | **Memory between rounds** (cross-testing 2026-12-01): a new version (round N+1) is reviewed together with the lawyer's decisions of round N, sent by the browser (nothing stored). Block "Our requested edits" shows each accepted edit as *Accepted* (our wording found ≥ 85 % or the clause deleted) / *Changed — meets the playbook* / *Changed — check* / *Not accepted*; the same in the report. An edit rejected in an earlier round stays rejected on its card ("You rejected this edit in round N") until the lawyer accepts it; a card for an edit asked for and not accepted says so with our earlier wording. A clause deleted at our request is not reported as missing in the observations | F5 | Must | ✅ |
| FR-020 | Our company is set in the playbook (`our_company`: name, aliases, seat — ADR-0012); NDA-02 compares the court's seat with it, and the Claude mode reviews from its position | F3 | Must | ✅ demo: fictional Alfa Logistics sp. z o.o. |

## 3. Non-functional requirements

| ID | Requirement | Metric / criterion | Status |
|----|-------------|--------------------|--------|
| NFR-001 | Confidentiality | Text is masked before the LLM; contracts are not stored on the server; the model is not trained on the data | ✅ v0.2 stores nothing (rounds live only in the browser) |
| NFR-002 | Storage and processing in the EU | Hosting and LLM processing in the EU | 🟡 demo hosted in the EU (Render, Frankfurt — ADR-0008); LLM processing in the EU open |
| NFR-003 | Speed | NDA review ≤ 60 s (Claude), ≤ 1 s (rules) | ✅ rules: < 0.1 s |
| NFR-004 | Transparency | Each finding: verbatim quote, clause reference, legal provision | ✅ |
| NFR-005 | Human-in-the-loop | The "sign / send edits" decision is made only by the lawyer; nothing is sent to the counterparty automatically; disclaimer on screen and in the report | ✅ |
| NFR-006 | Measurability | Review time "before/after" and number of rounds are recorded in the pilot | ⬜ pilot needed |
| NFR-007 | Easy start | The prototype starts with one command without installing packages | ✅ `python3 app/server.py` |
| NFR-008 | Reliability of provisions | The AI does not invent articles: references to provisions come only from the playbook; legal source excerpts are quoted verbatim from the library | ✅ rules; Claude mode — the server inserts provisions from the playbook; "Legal sources" — verbatim, checked by autotests |

## 4. Acceptance criteria v0.2 (autotests `app/tests`, 12 tests)
- Sample `nda_counterparty_v1.txt` → 6 red flags (law, court, perpetual term, exceptions, penalty, non-solicitation); the representative's name replaced with `[NAME_1]`.
- Sample `nda_counterparty_v3.txt` → 5 people, one placeholder per person; no surname remains in the text, including in the signature block, in the form "J. Przykładowy" and in the case form "Przykładowego"; "Alfa Logistics sp. z o.o.", job titles and contract terms ("Receiving Party") are not masked.
- Every finding has a legal provision; NDA-06 — KC art. 484.
- Sample v2 as round 2 → law and term OK, new risk NDA-07 (indemnity), § 6 removed.
- A report with the "send edits" decision contains an "Edits to send to the counterparty" section with the accepted edits; with the "sign" decision — "Ready for signing".
