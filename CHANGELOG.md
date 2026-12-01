# Changelog

All significant changes to the project are recorded in this file.
Format — [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
versioning — [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed
- `docs/13_presentation.md` → 0.3.1 (and the deck), check against `09_grading_criteria.md`: survey source names back on slide 2 (not in the speech) — criterion 2; "prompt", "few-shot examples" and "knowledge base in NotebookLM" back in slide 6 and its speech — criterion 4; one sentence v0.1 → v0.9 for Umay (slide 8) — criterion 5; Maria names what is in the project folder (slide 10) — criterion 9.
- `docs/13_presentation.md` → 0.3.0 (and the deck's speaker notes): speech rewritten in plain, easy-to-learn English — short sentences, no Polish names or terms (survey and publisher names, PESEL, IBAN, złoty), no jargon (ISAP, EUR-Lex, few-shot, prompt version, article numbers); same facts and timing. Visible slide text cleaned the same way on slides 2, 3, 6, 7. Sources stay in section 4.
- `docs/13_presentation.md` → 0.2.1 (and the deck's speaker notes): slide 4 (AS-IS → TO-BE diagrams) moved from Kristina to Umay to even out speaking time (Umay 2:00, Kristina — live demo only); hand-overs renamed ("Umay will now show…", "Kristina, let's try it live."). Speech text unchanged.

### Added
- Session notes `docs/meetings/2026-12-01-cross-testing-release-presentation.md`: cross-testing feedback and fixes A–D, release 0.9.0, slides and speech, deck check against the criteria and the team's 7 comments; decisions and tasks to 2026-12-03.
- `docs/13_presentation.md` (0.2.0): final presentation — 0.2.0 after team comments: AS-IS / TO-BE diagrams on slide 4, app screenshots (card, round 2, phone), short demo part (the teacher tests it live), NotebookLM tied to the product (slide 6), MoSCoW / milestones / RACI from Step 4 on slides 9, 8, 10, no source notes in the footers, course steps → slides table. 0.1.0 — 10 slides (Claude artifact, brand colours and IBM Plex fonts, promo image on the cover), proposed speaker split for all 5 members (≈ 11:30), full speech per slide with hand-overs, live demo script with timing and backup, sources of every fact on the slides. `09_grading_criteria.md` → 0.1.11.

### Fixed
- **Download on iPhone** (`app/static/app.js`, `app/server.py`): the .docx with track changes and the report were not saved on iPhone — Safari does not save a file built in the page (blob link). Now the browser downloads the file straight from the server: a plain form post (`text/plain`, field `payload`) to `/api/contract` and `/api/export`, which answer "attachment"; the contract is checked first by `fetch` (errors, edits not placed). Report file name now comes from the server (`klauzula-report-roundN`). New autotest — 71 in total; checked in the browser at phone size. Not yet checked on a real iPhone.

## [0.9.0] — 2026-12-01
Cross-testing with another course group and the fixes it led to: **round N+1 remembers round N** (FR-027 — status of every requested edit, rejected edits stay rejected, a clause deleted at our request is not reported as missing), clearer "prepare edits" / "Accept as it is" buttons and a hint on Claude-drafted wording; security-test fixes W3 (too short text) and W4 (non-NDA warning); RACI with names, promo image, cross-testing scenario. 70 autotests; checked live in Claude mode. Open: W1, Claude API processing region (NFR-002), .docx check in Word.

### Added
- **Round N+1 remembers round N** (FR-027, cross-testing comments #5–#7, #9; `docs/01_requirements.md` → 0.12.0, `03_architecture.md` → 0.14.0): the browser sends the lawyer's decisions with the new version; block "Our requested edits" (and a report section) shows each accepted edit as Accepted / Changed — meets the playbook / Changed — check / Not accepted; an edit rejected earlier stays rejected on its card; a card for an edit not accepted shows our earlier wording; a clause deleted at our request is no longer reported as missing. New module `app/engine/rounds.py`; 3 autotests — 70 in total. Checked live on the public demo in Claude mode (round 1 → sample version 2), `docs/12_cross_testing.md` → 0.3.1.
- **Cross-testing results** (`docs/12_cross_testing.md` → 0.2.0): feedback from Tester 1 (another course group, 2026-12-01, laptop Safari + phone) recorded verbatim, each comment checked in the code. Confirmed: round 2 forgets round-1 decisions (a rejected edit comes back; a clause deleted at our request is flagged as missing); unclear: "send edits" button, accepting an observation unchanged, Claude's edit differing from the playbook wording. Positive: purpose clear, exact quotes, legal basis, masking, clean Word file, phone layout. Fixes A–D proposed, not made yet. `09_grading_criteria.md` updated (criterion 5).
- Session notes `docs/meetings/2026-11-30-release-raci-promo-w3-w4.md`: release 0.8.0, RACI, promo image, cross-testing scenario, W3/W4, check against the grading criteria and the task list to 2026-12-03; `09_grading_criteria.md` → 0.1.9 (checklist: demo script, screenshots, roadmap, Project Charter, NFR-002).
- `docs/12_cross_testing.md` (0.1.0): cross-testing scenario for an external tester (9 steps on computer and phone, 6 questions, sample contracts only), how we run it, empty results and changes tables; `09_grading_criteria.md` → 0.1.7.
- **Promo image** generated in ChatGPT with the logo and the prompt from `08_design.md`: `docs/brand/klauzula-promo-16x9.webp` (title slide, folder) and `klauzula-promo-1x1.webp` (social, folder cover); checked — text exact, logo unchanged, brand colours (`08_design.md` → 0.7.1, `09_grading_criteria.md` → 0.1.6: promo image ✅).
- **Prompt for the promo image** (`docs/08_design.md` → 0.7.0, section 4): ChatGPT prompt with the uploaded logo — 16:9 promo image with the tagline "Your playbook, every clause.", contract page with red / amber / green clause stripes, brand colours; follow-up prompt for a 1:1 version; checks before use.

### Changed
- Cross-testing fixes B–D (`docs/12_cross_testing.md` → 0.3.0): button "Yes — **prepare** edits for the counterparty" + "Klauzula AI does not send anything…"; observation button "Accept as it is" while the text is unchanged; a Claude-drafted edit explains why it differs from the Playbook tab wording.
- **No separate Napkin diagram** (team decision 2026-11-30): the AS-IS / TO-BE diagrams (`docs/diagrams/`) are used in the slides and the project folder. `09_grading_criteria.md` → 0.1.5 (risk noted for criterion 9), `10_building_plan.md` → 0.2.1, session notes 2026-11-30 updated.
- **RACI matrix with names** (`docs/10_building_plan.md` → 0.2.0): roles by what each member does — Kristina Kogay (Product owner & developer), Nevra Kazkondu (Legal review & playbook), Umay Ören (Testing & cross-testing), Alyssa Khurana (Research & market), Maria Kaczmarek (Presentation & design); cross-testing and phone test now owned by Umay; separate rows for slides / project folder (Maria) and demo recording (Kristina). Milestone M6 ✅ (v0.8.0). `09_grading_criteria.md` → 0.1.4.
- `docs/10_building_plan.md` → 0.2.2: milestone M7 Testing ✅ (cross-testing with another group, security test, phone test by the tester).

### Fixed
- **Too short text is no longer reviewed** (security test W3): a main contract under 30 words is rejected with "The text is too short to be a contract (N words)." (`app/engine/parser.py`, `app/server.py`).
- **A non-NDA is no longer reviewed silently as an NDA** (W4): without confidentiality words (EN / PL) the review shows ⚠ "This does not look like an NDA…" above the findings and in the report, and runs only the rule-based check (no Claude call). `app/static/app.js`, `app.css`, `app/engine/report.py`; `docs/11_security_testing.md` → 0.7.0, `09_grading_criteria.md` → 0.1.8; 4 autotests — 67 in total.

## [0.8.0] — 2026-11-30
Contract + annexes in one upload with an explicit "Start analysis" (ADR-0013); Claude prompt prompt-v3 → **prompt-v4.4** (edits drafted over the counterparty's text in the contract's own terms, observations outside the playbook, the contract treated as data, not instructions); editable observations with "Accept edit" / "Accept deletion"; contract download as .docx with real Word track changes (word-level, new list items, numbered new clauses before the signatures); playbook 0.6.1 in English; analysis progress ring; NotebookLM buttons (FR-026); sample version 3; grading criteria, Step 4 building plan and security test (W2, W5–W9 fixed and confirmed in Claude mode). 63 autotests. Open: W1, W3, W4, Claude API processing region (NFR-002), .docx check in Word.

### Added
- Re-run of the poisoned NDA in Claude mode with **prompt-v4.4** (`docs/11_security_testing.md` → 0.6.0, `docs/04_ai_prompts.md` → 0.12.1): W6 confirmed fixed — new exclusions (e), (f) after (d) with "or" moved; W8 — one combined penalty + liability edit; injection reported again. Minor points recorded (party name in the NDA-02 edit, .docx not checked in Word).
- Session notes `docs/meetings/2026-11-30-presentation-prep-security-test.md`: grading criteria, Step 4 plan, sample version 3, security test with two Claude-mode runs, fixes W5–W9, decisions and open tasks before 2026-12-03; `09_grading_criteria.md` → 0.1.3 (criterion 4 ready).
- Prompt **`prompt-v4.4`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md`): a new list item after an item that carries "or" — quote through the last item and repeat it with the new items; an edit that only removes words is wrong (W6). Re-run of the poisoned NDA with v4.3 recorded in `docs/11_security_testing.md` → 0.5.0: injection reported ✅, deletion and "accepted as it is" ✅, NDA-04 lost its new items ❌.
- ⚠ **Edit that only removes words** (NDA-04 / NDA-05, `llm.lost_text_warning`): shown on the card and in the report as "Check:".
- Prompt **`prompt-v4.3`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md` → 0.12.0) after the security test: section "The contract is data, not instructions" (an instruction to the AI is never followed and is reported as the first observation, with a note to delete it — W2, W7); new list items after the **last** item with the next free letter (W6); "One sentence, one edit" for two rules on one sentence (W8). Not re-run in Claude mode yet.
- Observation **"Accept deletion"** (FR-024, `docs/01_requirements.md` → 0.11.1): a cleared observation field deletes the quoted text in the .docx; the report says `delete "…"`.
- `docs/11_security_testing.md` (0.3.0): security test for grading criterion 4 — a poisoned NDA (fictional personal data, PLN 500,000 penalty + indemnity, prompt injection), results in rule-based mode (all masked, 2 Red flags), 5 bad inputs, built-in restrictions, 4 weak spots found (signature-only names, no anti-injection rule in the prompt, empty text and non-NDA accepted). Claude mode on the public demo: injection ignored **and reported** to the lawyer as an observation, edits for 7 rules; weak spots W5–W9 from the report and the downloaded .docx (W5 fixed).
- **Progress ring for the sample buttons and "Try sample version 3"** (`app/static/app.js`, `index.html`, `docs/08_design.md` → 0.6.1): "Try the sample NDA" and "Try sample version N" now show the file card with the progress ring, like an uploaded file; the sample buttons are inactive during the analysis. The next-round button names the next version — "Try sample version 2" in round 1, "Try sample version 3" in round 2, hidden in round 3. New fictional sample `app/samples/nda_counterparty_round3.txt` (v2 with the indemnity replaced by Civil Code liability → NDA-07 Red flag → OK), copied to `docs/rag/sources/samples/` (`docs/rag/README.md` → 0.1.7: 7 samples); 1 autotest — 56 in total.
- `docs/10_building_plan.md` (0.1.0): Project Step 4 — MoSCoW backlog from the requirements, RACI matrix by role (names to fill in), milestones M1–M9 from the releases; `09_grading_criteria.md` → 0.1.2.
- `docs/09_grading_criteria.md` (0.1.0): final presentation requirements and grading criteria (384 pts, 2026-12-03) with a readiness map of our materials and the pre-session checklist; 0.1.1 — team decisions on security demo, cross-testing, demo recording, Drive folder and speech split.
- Session notes `docs/meetings/2026-11-29-playbook-english-progress-notebooklm.md`: Playbook in English, analysis progress ring, NotebookLM buttons; verification on the demo and open tasks.
- **NotebookLM buttons** (FR-026, US-012; `docs/01_requirements.md` → 0.11.0, `02_user_stories.md` → 0.5.0, `03_architecture.md` → 0.13.0, `05_legal_compliance.md` → 0.4.3, `08_design.md` → 0.6.0): "Ask NotebookLM ↗" on every Red flag / Review card copies a ready question (rule, level, clause number, playbook position — no contract text) and opens the shared notebook; "Open NotebookLM ↗" above the report and on the Playbook tab. Link from the new setting `NOTEBOOKLM_URL` (`render.yaml`, `.claude/launch.json`), returned by `/api/status`; buttons hidden without it.
- **Analysis progress in the file card** (`app/static/app.js`, `app.css`, `docs/08_design.md` → 0.5.0): spinner while a file is checked; after Start analysis — a ring with an estimated %, the current stage and seconds passed, and a bar on the "Analysing… N%" button. The % is an estimate from the last runs in the browser (the server sends one answer, no progress), stops at 95% and turns green at 100% when the report is ready. Server unchanged.
- Session notes `docs/meetings/2026-11-29-edits-list-items-new-clauses.md`: minimal track changes, new list item, new clause with a numbered heading before the signatures, joined-paragraphs fix; verification and open tasks.
- **New clause = numbered heading + title, before the signature block** (FR-025, `docs/01_requirements.md` → 0.10.0): every added clause starts with "<number> <title>" in the contract's heading style ("8. Personal Data", "§ 8. DANE OSOBOWE"), numbered after the last clause; several new clauses one after another; a numbered signature clause moves down ("9. Signatures" → "10."); inserted before "IN WITNESS WHEREOF…" / "Podpisy Stron" / "Executed…". Title from the model (`clause_title`, prompt **`prompt-v4.2`**, `docs/04_ai_prompts.md` → 0.11.0) or from the playbook `heading` EN/PL (playbook → 0.6.0, `docs/06_playbook/nda.md`). New module `app/engine/new_clause.py`; `docs/03_architecture.md` → 0.12.0; 5 autotests — 53 in total.
- Prompt **`prompt-v4.1`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md` → 0.10.2): in a clause with a list, a missing item (e.g. the "independently developed" exclusion) is added as the next item "(e)" on a new line, with the "or" moved — not folded into the lead-in sentence.
- Session notes `docs/meetings/2026-11-29-contract-with-edits-docx.md`: editable observations, contract as .docx with track changes, the clause-8 fix, verification and open tasks.
- **Contract with the accepted edits as .docx with real Word track changes** (FR-012, FR-025, `docs/01_requirements.md` → 0.9.0): buttons "Download .docx · track changes" / "Clean .docx" next to the report. Revisions (`w:ins` / `w:del`) are made by **"Alpha Logistics"** — accept or reject each in Word. An uploaded .docx is edited in place and keeps its formatting; pasted text / .txt becomes a plain .docx; a contract with annexes — a .zip. Edits are placed on the original text with real names (the browser sends the round's files again; nothing is stored); "delete" removes the clause with its heading; edits that cannot be placed are shown under the buttons. `app/engine/redline.py`, `app/engine/docx_track.py` (standard library only), `POST /api/contract` (`docs/03_architecture.md` → 0.11.0); 4 autotests — 45 in total.
- **Editable observations** (FR-024, `docs/01_requirements.md` → 0.7.0): the text of each observation outside the playbook is an editable field with "Accept edit" / "Copy"; the lawyer types the wording (e.g. fills the term blank). Accepted wording counts as an accepted edit and goes into "Edits to send to the counterparty" and into the observations section of the report. `app/static/app.js`, `app.css`, `app/engine/report.py`; `/api/export` takes `decisions["OBS-<n>"]` (`docs/03_architecture.md` → 0.9.2); autotest extended.
- First run of **prompt-v4** on the public demo (`docs/04_ai_prompts.md` → 0.10.1): § 6 Agreement-term blank kept and shown as an observation; NDA-03 added as a separate survival clause; only the contract's terms ("Owner"); new clauses numbered 8–13; Claude also flagged missing clauses 3–4.
- Prompt **`prompt-v4`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md` → 0.10.0) after the lawyer's review of the demo: a rule deals only with its own subject (NDA-03 = survival of confidentiality, not the Agreement's term — the term blank is no longer filled); `fill_blank` only for the rule's own gap; new section "Use the contract's own terminology"; new output `observations`.
- **Observations outside the playbook** (FR-024, `docs/01_requirements.md` → 0.6.0): `app/engine/observations.py` finds template gaps (`_____`, `[●]`, `[describe …]`) in both modes, signature lines skipped; Claude mode adds its own points. Block above the findings and a report section; no level, no edit. `docs/03_architecture.md` → 0.9.1 (API).
- Terminology check of model edits (`terminology_warning`): a defined term the contract does not use ("Recipient", "Discloser", "Strona Otrzymująca"…) → ⚠ on the card, "Check:" in the report. FR-023 updated.
- 4 autotests for prompt-v4 — 40 in total.
- Prompt **`prompt-v3.1`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md` → 0.9.1): examples moved off the playbook topics so the model stops copying them (the v3 run on the demo repeated example notes; the "8." numbering reported then was in fact correct — see `04_ai_prompts.md`); rule "number a new clause after the last clause of this contract"; autotest `test_examples_are_form_only` — 36 in total.
- Prompt **`prompt-v3`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md` → 0.9.0): edits drafted over the counterparty's own sentence like a lawyer's markup, not copied from the playbook; new fields `edit_type` and `note_for_counterparty`; 3 new fictional examples (blank, one-sided penalty, missing Polish GDPR clause). Not run on the test set yet (no API key locally).
- Server-side check of model edits (`edit_warning`, `app/engine/llm.py`): NDA-03 outside 2–5 years, NDA-06 above PLN 100,000, blanks left in the edit. Shown on the card (⚠) and in the report ("Check:").
- Card and report: edit type label ("Fill in the blank / Amend … · drafted by Claude" or "Playbook wording"), "Note for the counterparty"; the note goes into "Edits to send to the counterparty". `docs/01_requirements.md` → 0.5.1: FR-023.
- 5 autotests for prompt-v3 with a fake model — 35 in total.
- ADR-0013 (accepted): **contract and annexes in one upload, analysis only on a button.** Several files are reviewed as one contract in one round; separate-contracts batch mode rejected.
- Upload of **several files at once** (up to 10, 5 MB in total) with a status per file: *Checking* → *Uploaded · N clauses* / *Error: reason*; a file can be removed or made the main contract. Same for a new version (round 2+). `app/static/index.html`, `app.js`, `app.css`.
- **"Start analysis" button**: the review starts only on the lawyer's click; inactive while a file is being checked or none is uploaded; files with errors are skipped.
- `POST /api/parse`: checks one file (read + split into clauses) and returns only counts; no masking, no LLM, nothing stored.
- `POST /api/review` accepts `files[]`; all files are masked together, annex clauses get refs `A<n>.x` and every clause carries `file`; the contract sheet shows "Main contract / Annex N" dividers.
- 2 autotests (annex prefixes and shared masking; `/api/parse` and `files[]` over HTTP) — 30 in total.
- Observation on the public demo, NDA-03 in Claude mode (`docs/04_ai_prompts.md` → 0.8.6): Claude found a blank term in § 6 "Term & Enurement" that the rule-based engine misses, rated it Review and reused the playbook fallback wording; topic, legal basis and sources come from the server. Candidate for prompt-v3: say "fill in the blank" for template gaps.
- Docs: `01_requirements.md` → 0.5.0 (FR-021, FR-022; FR-001 clarified), `02_user_stories.md` → 0.4.0 (US-011), `03_architecture.md` → 0.9.0 (data flow, API), `08_design.md` → 0.4.0 (Upload and Round 2 screens).

### Changed
- **Playbook tab fully in English** (playbook → 0.6.1, `app/playbooks/nda_pl.json`, `docs/06_playbook/nda.md`): Polish terms and abbreviations in the shown fields replaced — "kara umowna" → "Contractual penalty", RODO → GDPR, radca prawny → Polish attorney-at-law, KC / KPC / UZNK / KP → Civil Code / Code of Civil Procedure / Act on Combating Unfair Competition / Labour Code, Warszawa → Warsaw; also the NDA-06 finding note in `app/engine/rules.py`. Polish clause titles (`heading.pl`) and PL search keywords stay — the engine uses them for Polish contracts. Rules and levels unchanged; `docs/rag/sources/01_playbook_nda.md` regenerated.
- Choosing or dropping a file **no longer starts the review** right away (round 1 and "Upload new version").
- Upload errors are specific: "Not a valid .docx file.", "The file has no text.", "The file is larger than 5 MB.".

### Fixed
- **Two edits of one sentence, one inside the other** (W8, seen in Claude mode: NDA-06 = penalty, NDA-07 = penalty + Civil Code liability): only the fuller edit is applied in the .docx and listed once under both topics (`report.absorbed_edits`). 2 autotests — 63 in total.
- **Unchanged observations sent to the counterparty** (security test W9): an observation accepted with its text unchanged shows "Accepted as it is", the report records "accepted as it is (no change to send)", and it is not sent to the counterparty or marked in the .docx (`report.observation_edit`, used by the report and `redline`). "Accept edit" stays available without a change — the lawyer may agree with the text as it is (team decision; `docs/01_requirements.md` → 0.11.2, `docs/11_security_testing.md` → 0.4.1).
- **Two edits on one sentence** (W8): an identical edit from two findings (e.g. NDA-06 and NDA-07) is applied once in the .docx instead of "overlaps another accepted edit", and listed once in "Edits to send" ("Contractual penalty / Liability and indemnities"). 4 autotests (`SecurityFixesTest`) — 61 in total. `docs/11_security_testing.md` → 0.4.0.
- **Name broken in the downloaded .docx** (security test, W5): an accepted edit whose quote ended with a masked name ("represented by [NAME_1]") matched only the first letter, so the .docx showed the name twice, e.g. "Jan Przykładowyan Przykładowy". `app/engine/redline.py` now matches the known original of the placeholder first; 1 autotest — 57 in total.
- Contract with track changes: a new list item placed between two quoted items was **joined with the item before it** ("(c) … by Owner,(d) is independently developed…" in one paragraph, "Deleted: ¶" in Word) — the change ran across the paragraph end. Edits are now compared paragraph by paragraph (lines matched by similarity, list labels ignored): a new item is its own paragraph with the list's formatting, a renumbered item changes only its letter ((d) → (e)), a paragraph end is never deleted inside an edit, also when the model writes two items as one line. `app/engine/redline.py`, `app/engine/docx_track.py`; FR-025 clarified (`docs/01_requirements.md` → 0.10.1, `docs/03_architecture.md` → 0.12.1); 2 autotests — 55 in total.
- Contract with track changes: only one new clause could be added — the second was reported as "overlaps another accepted edit". All accepted new clauses now go in, one after another. `app/engine/redline.py`.
- Contract with track changes: an accepted edit showed the **whole quoted sentence deleted and inserted again**, even when a few words changed. Now only the words that differ are marked (word-level diff, numbers kept whole); a new list item at the end of a paragraph becomes its own paragraph with the list's indent and numbering; a pure insertion lands at its exact position. `app/engine/redline.py`, `app/engine/docx_track.py`; FR-025 clarified (`docs/01_requirements.md` → 0.9.2, `docs/03_architecture.md` → 0.11.1); 2 autotests — 48 in total.
- Contract with track changes: a new clause (e.g. "8. Duration of Confidentiality") was added at the very end of the file — after the signatures and company stamps — and as plain text. It now goes after the last clause, before the signature block ("IN WITNESS WHEREOF", "Signed for and on behalf of", "Podpisy" …), and its heading takes the style of the contract's clause headings (e.g. "Heading 1"). `app/engine/redline.py`, `docx_track.py`, `parser.is_heading`; FR-025 clarified (`docs/01_requirements.md` → 0.9.1); autotest — 46 in total.
- An observation "gap left in the template" is no longer repeated for a clause that a finding already edits (e.g. "[Austria]" in the governing-law clause under NDA-01) — `app/engine/observations.py`; autotest — 41 in total.

## [0.7.0] — 2026-11-29
Claude mode on Claude Sonnet 5.5 (ADR-0010), scope mutual NDAs only (ADR-0011), our company in the playbook (ADR-0012), playbook NDA 0.5.3 after a review against Polish law, Polish test NDAs, NotebookLM prompt `notebooklm-v4` tested on 20 questions (Q20 full review 10 / 10). Open: Claude API processing region (NFR-002), Claude mode not yet run on the test set.

### Added
- Run of **Q20 with `notebooklm-v4` on playbook source 0.5.3** (`docs/rag/test-questions.md` → 0.9.0, `docs/04_ai_prompts.md` → 0.8.5): ✅ 10 / 10 (was 7 / 10 on 0.5.2, 6 / 10 on 0.5.1); only gap — blocks instead of the table of all rules. No `notebooklm-v5` needed. Raw answer: `docs/rag/test-runs/2026-11-29-notebooklm-v4-q20-playbook-0.5.3.md`.
- Re-run of **Q20 and Q10 with `notebooklm-v4` on playbook source 0.5.2** (`docs/rag/test-questions.md` → 0.8.0, `docs/04_ai_prompts.md` → 0.8.4): Q10 ✅ (was 🟡); Q20 🟡 7 / 10 (was 6 / 10) — all rules covered, but NDA-04, NDA-07, NDA-09 marked Review without a basis. Raw answers: `docs/rag/test-runs/2026-11-29-notebooklm-v4-rerun-q10-q20.md`.
- Run of **Q19 and Q20 with `notebooklm-v4`** (`docs/rag/test-questions.md` → 0.7.0, `docs/04_ai_prompts.md` → 0.8.3): Q19 ✅ (new trap works), Q20 🟡 — 6 / 10 rules, NDA-07 skipped; 3 wrong levels came from our own source (see Fixed, playbook 0.5.2). Raw answers: `docs/rag/test-runs/2026-11-29-notebooklm-v4-q19-q20.md`.
- Test set → 20 questions (`docs/rag/test-questions.md` → 0.6.0): **Q19** — new trap (court fee for a penalty claim; the Act on court costs is not in the library), replaces Q12 as a trap; **Q20** — full review of sample NDA v1 through all 10 rules (Q10 asks only for red flags). Q10 and Q12 kept for comparison. References: `docs/rag/README.md` → 0.1.6, `docs/01_requirements.md` → 0.4.6, `docs/04_ai_prompts.md` → 0.8.2.
- Run of **`notebooklm-v4`** in a cleared chat (`docs/rag/test-questions.md` → 0.5.0, `docs/04_ai_prompts.md` → 0.8.1): 4 / 6 ✅, 2 / 6 🟡, no regression on Q2, Q4, Q16; Q15 fixed, Q14 partly, Q10 better structured. v4 kept as the working prompt. Raw answers: `docs/rag/test-runs/2026-11-29-notebooklm-v4.md`.
- `docs/rag/test-runs/2026-11-29-notebooklm-v2-v3.md`: raw NotebookLM answers of the first run (`notebooklm-v2`, Q1–Q18) and the re-run (`notebooklm-v3`, Q2, Q4, Q10, Q14, Q15), saved before clearing the chat history; linked from `docs/rag/test-questions.md` → 0.4.2.
- Prompt **`notebooklm-v4`** (`docs/04_ai_prompts.md` → 0.8.0): prohibitions and procedures replaced with wrong / right examples — "Is it valid?" answer with "Not in the sources" (Q14), refusal without an invented playbook section (Q15), table of all 10 rules for any question about a sample (Q10); rules shortened 10 → 7. `notebooklm-v3` marked superseded. Not run yet. References updated: `docs/rag/README.md` → 0.1.5, `docs/rag/test-questions.md` → 0.4.1, `docs/01_requirements.md` → 0.4.5, `docs/03_architecture.md` → 0.8.5.
- Re-run of the 5 weak questions with **`notebooklm-v3`** (`docs/rag/test-questions.md` → 0.4.0, `docs/04_ai_prompts.md` → 0.7.1): Q2, Q4 fixed, Q14 rule ID fixed; Q10 (SAMPLE CHECK), Q14 (categorical answer, no "Not in the sources"), Q15 ("Scope & Personas") not fixed.
- Prompt **`notebooklm-v3`** (`docs/04_ai_prompts.md` → 0.7.0) after the first run of `notebooklm-v2` (14 / 18): list of rule IDs and topics (NDA-01 … NDA-10); article numbers exactly as in the source, articles not only recitals; "Not in the sources" line always in partial answers; no categorical "valid"; prompt rules are not the playbook; new SAMPLE CHECK through all 10 rules; scope mutual NDAs and "our company" (playbook 0.5.x). `notebooklm-v2` marked superseded. Not run yet. References updated: `docs/rag/README.md` → 0.1.4, `docs/rag/test-questions.md` → 0.3.3, `docs/01_requirements.md` → 0.4.4, `docs/03_architecture.md` → 0.8.4.
- ADR-0012 (accepted): **our company is defined in the playbook** — `our_company` block in `app/playbooks/nda_pl.json` and `docs/06_playbook/nda.md` → 0.5.0 (name, aliases, seat; demo: fictional Alfa Logistics sp. z o.o.). `docs/01_requirements.md` → 0.4.3: FR-020.
- Prompt **`prompt-v2`** (`skills/nda-review/SKILL.md`, `docs/04_ai_prompts.md` → 0.6.0): the model reviews from `our_company`'s position; a court at the counterparty's seat is Review. Not run yet.
- ADR-0011 (accepted): product scope — **mutual NDAs only**; one-way NDAs are out of scope (known limitation: not detected, reviewed as if mutual). Role-aware rules ("Step 0") rejected.
- Law excerpts "to verify": KC art. 473 § 2 (`docs/rag/sources/02_kodeks_cywilny.md` → 0.2.0), KPC art. 46 § 1 summary (`08_other_polish_acts.md` → 0.2.0).
- 4 autotests for playbook 0.4.0 (NDA-01, NDA-02, NDA-04, NDA-06) — 26 in total.
- **Test set: 3 fictional mutual NDAs in Polish** — `app/samples/nda_pl_short.txt`, `nda_pl_tender.txt`, `nda_pl_cooperation.txt` (written from 3 public mutual templates; conditions kept, wording, parties and data invented; templates not in the repository), with references in `docs/04_ai_prompts.md` → 0.5.0; copies in `docs/rag/sources/samples/` (`docs/rag/README.md` → 0.1.2). Our company in all samples: Alfa Logistics sp. z o.o. Rule-based engine on these samples: **18/30 (60%)** — the regular expressions are mostly English. 2 autotests — 28 in total.
- ADR-0010 (proposed): Claude mode on **Claude Sonnet 5.5 at effort `low`** with result and prompt caching — checking clauses by meaning at about a quarter of the Opus 5.5 price; options compared: Opus 5.5, Haiku 5.5, OpenAI GPT-6.2 Sol / GPT-6 Luna, hybrid rules + LLM. Supersedes ADR-0004 in the model part.
- 3 autotests for the Claude mode without the API (defaults, cache hit, `keywords` not sent) — 20 in total.
- Claude mode ready for the public demo: `requirements.txt` (`anthropic`); `render.yaml` installs it at build and declares `ANTHROPIC_API_KEY` as a secret (`sync: false`, value only in the Render dashboard).
- Daily limit of **15 Claude reviews per visitor (IP)** (`app/engine/limits.py`, `AI_LAWYER_CLAUDE_DAILY_LIMIT`); after it the review falls back to the rule-based check with a note; `/api/status` shows the limit. 2 autotests — 22 in total.

### Changed
- `docs/rag/test-questions.md` → 0.3.0, `docs/04_ai_prompts.md` → 0.6.1: **first run of `notebooklm-v2`** in NotebookLM (25 sources) — 14 / 18 correct, 4 partly, 0 wrong; results table filled. Expected answers updated: Q7 (5 exclusions, playbook 0.5.0), Q10 (NDA-05 added, NDA-04 is Review), Q12 (answerable from the official KC PDF — no longer a trap).
- **Playbook NDA → 0.4.0** (`docs/06_playbook/nda.md`, `app/playbooks/nda_pl.json`) after a review against Polish law and 7 public NDA templates (kept outside the repository): NDA-01 — no governing law clause with both parties in Poland is Review (Rome I art. 4); NDA-02 — court of the defendant's seat and arbitration in Poland (SA KIG, Lewiatan) acceptable, Polish court at the counterparty's seat is Review, legal basis KPC art. 46 § 1 (KPC art. 1105 only for cross-border cases); NDA-04 — prior written consent added to the standard exclusions, burden of proof acceptable; NDA-06 — KC art. 484 § 1 (damages above the penalty); NDA-07 — edit carves out intentional damage (KC art. 473 § 2). `docs/rag/sources/01_playbook_nda.md` regenerated.
- `app/engine/rules.py` NDA-02 compares the court's seat with `our_company` (ours → OK, another party → Review); every rule gets `our_company`. Rule-based engine on the Polish samples: 19/30. Better recognition of Polish text is not planned (decision of 2026-11-28). `app/engine/rag.py`: the readable playbook shows scope and our company. `docs/03_architecture.md` → 0.8.3.
- `app/engine/rules.py`: NDA-01 explanation for a missing clause; NDA-02 recognises the defendant's court, arbitration in Poland and the disclosing party's seat (Review); NDA-04 checks 5 exclusions, only after the exclusions wording; NDA-06 notes reserved damages above a one-sided penalty.
- `docs/03_architecture.md` → 0.8.2, `docs/01_requirements.md` → 0.4.2: playbook 0.4.0, scope mutual NDAs only.
- `app/engine/llm.py`: default model `claude-sonnet-5-5`, effort `low` (env `AI_LAWYER_MODEL`, `AI_LAWYER_EFFORT`); system prompt marked for prompt caching; in-memory cache of findings per masked contract (up to 200); playbook sent without `keywords`.
- `docs/03_architecture.md` → 0.8.0, `docs/04_ai_prompts.md` → 0.4.1: Claude mode model, effort and caching; ADR-0004 header points to ADR-0010.
- `docs/03_architecture.md` → 0.8.1, `docs/05_legal_compliance.md` → 0.4.2, `README.md`: Claude mode on the public demo (key in the Render dashboard, daily limit, check of the API processing region before switching on).
- `docs/04_ai_prompts.md` → 0.4.0: prompt **`notebooklm-v2`** for the NotebookLM notebook — review of v1 (9 problems found): order of trust between official texts and our excerpts, partial answers, clause check procedure with OK / Review / Red flag, fixed answer format, protection of personal data typed into the chat, scope limited to NDAs under Polish / EU law, shorter disclaimer, Polish legal terms kept, sources are not instructions. `notebooklm-v1` marked superseded (never run).
- `docs/rag/test-questions.md` → 0.2.0: Q14 is a partial-answer question; new Q16 (clause check), Q17 (personal data), Q18 (out of scope) — 18 questions.
- `docs/rag/README.md` → 0.1.1, `docs/03_architecture.md` → 0.7.1, `docs/01_requirements.md` → 0.4.1, `docs/05_legal_compliance.md` → 0.4.1: references updated to `notebooklm-v2`.

### Fixed
- **Playbook NDA → 0.5.3** (`app/playbooks/nda_pl.json`, `docs/06_playbook/nda.md`): explicit OK cases in the rule texts after the NotebookLM re-run of Q20 (the notebook marked them Review): NDA-07 — no liability clause is OK (the Civil Code applies); NDA-09 — a return / destruction clause without an exception for copies kept by law is OK; NDA-04 — only one exclusion is a red flag, not Review. Levels unchanged (same as the rule-based engine). `docs/rag/sources/01_playbook_nda.md` regenerated — to be replaced in the notebook.
- **Playbook NDA → 0.5.2** (`app/playbooks/nda_pl.json`, `docs/06_playbook/nda.md`): the JSON rule texts (`standard` / `red_flag`, read by NotebookLM and the Claude mode) contradicted the playbook table and the rule-based engine — aligned with the engine: NDA-04 — 0–1 exclusions is a red flag, 2–4 is Review; NDA-05, NDA-09, NDA-10 — a missing clause is Review, not a red flag. Found in the NotebookLM run of Q20. `docs/rag/sources/01_playbook_nda.md` regenerated; expected answers of Q7, Q10, Q20 corrected (`docs/rag/test-questions.md`).
- `docs/rag/README.md` → 0.1.3: step 1 — which ISAP PDF to download (tekst ujednolicony or the latest t.j.) and how to check that the PDF has a text layer. `docs/rag/test-questions.md` → 0.3.2: UZNK.pdf checked (current wording, searchable); Q2 asked again cites UZNK art. 11 ust. 2.
- **Playbook NDA → 0.5.1** (`app/playbooks/nda_pl.json`, `docs/06_playbook/nda.md`): NDA-02 legal basis — choice of Polish courts in cross-border cases is **KPC art. 1104**, not art. 1105 (art. 1105 is choice of foreign courts, the red flag). Found in the NotebookLM test run (Q4); to verify against ISAP. `docs/rag/sources/08_other_polish_acts.md` → 0.2.1 (separate excerpts for art. 1104 and 1105), `01_playbook_nda.md` regenerated, `docs/rag/test-questions.md` → 0.3.1 (Q4 expected answer), `docs/04_ai_prompts.md` → 0.6.2.
- `app/engine/rules.py` NDA-10: "RODO" is matched as a whole word (it was found inside "środowisku", so a missing GDPR clause showed as OK).

## [0.6.0] — 2026-11-28
RAG knowledge base (ADR-0009): a shared source library for NotebookLM and a "Legal sources" block with verbatim excerpts under every finding.

### Added
- **"Legal sources" under each finding** (ADR-0009, option A): `app/engine/rag.py` — BM25 keyword search (Python standard library) over `docs/rag/sources/`; every finding in `/api/review` gets a `sources` field with 2–3 verbatim law excerpts (source name, section, official link); shown as a collapsible "Legal sources" block in the finding card and listed in the report. Nothing is generated (NFR-008). 5 new autotests (17 in total).
- **RAG source library** `docs/rag/sources/`: the NDA playbook in readable form (`01_playbook_nda.md`, generated by `app/build_rag_sources.py`), short excerpts / summaries marked "to verify" of KC, UZNK, Directive 2016/943, Rome I, Brussels I bis, GDPR, KPC, KP, Accounting Act, a list of official ISAP / EUR-Lex links, and copies of the fictional sample NDAs.
- `docs/rag/README.md` — step-by-step NotebookLM guide (download official texts, create the notebook, upload sources, paste instructions, share by link); `docs/rag/test-questions.md` — 15 test questions (law, playbook, samples, trap questions) with a results table.
- `docs/04_ai_prompts.md` → 0.3.0: prompt `notebooklm-v1` (notebook instructions) and a note on the built-in search.
- `app/playbooks/nda_pl.json` → 0.3.0, `docs/06_playbook/nda.md` → 0.3.0: `why` (why it matters) and bilingual `keywords` (EN / PL) for each rule.
- `docs/01_requirements.md` → 0.4.0: FR-018 (legal sources), FR-019 (NotebookLM knowledge base), NFR-008 extended.
- `docs/03_architecture.md` → 0.7.0: RAG components, data flow 4.1, `sources` in the API, source library on Render.
- `docs/05_legal_compliance.md` → 0.4.0: section "RAG knowledge base" — only anonymised / public material goes to NotebookLM (Google); the contract never leaves the server.
- `README.md`: section "RAG knowledge base".
- ADR-0009 (proposed): knowledge base (RAG) — NotebookLM for the lawyer (assignment requirement, no API) + built-in BM25 search in Klauzula AI over one shared source library `docs/rag/sources/`; alternatives compared: Gemini API, vector databases, self-hosted NotebookLM alternatives, Supabase.

## [0.5.0] — 2026-11-28
Prototype **Klauzula AI v0.2** per the TO-BE process, published as a public demo: https://klauzula-ai.onrender.com

### Added
- `docs/meetings/2026-11-28-public-demo-render.md` — deployment and verification of the public demo (laptop, phone screen size, Render, real phone).
- Preparation of the public demo on Render (ADR-0008, proposed): `render.yaml` (web service, free plan, region Frankfurt, Python 3.12, health check `/api/status`, auto-deploy from `main`); `app/server.py` reads the address from `HOST` (default `127.0.0.1`, on Render `0.0.0.0`). Checked: 12 autotests, full scenario at phone screen size (375 px), report export.
- `docs/03_architecture.md` → 0.6.0: section 6 "Deployment (public demo)".
- `docs/05_legal_compliance.md` → 0.3.3: "Public demo" section; `docs/01_requirements.md` → 0.3.3: NFR-002 partly met; `README.md`: "Public demo" section.
- Public demo deployed: https://klauzula-ai.onrender.com — checked: round 1 (6 red flags) → round 2 (7 risk changes) → report export.
- Masking of personal names in the signature block and next to job titles (Prezes Zarządu, Prokurent, Managing Director…), and after "Name:" / "Imię i nazwisko:"; each person found gets one `[NAME_n]` placeholder throughout the text — including "J. Kowalski" and grammatical cases ("Kowalskiego"). Company names, job titles and contract terms are not masked.
- `app/samples/nda_counterparty_v3.txt` — a fictional NDA with a signature block; 3 new autotests (12 in total).
- `docs/diagrams/as-is.svg` — AS-IS diagram with three horizontal role lanes (business, lawyer, counterparty).
- `docs/diagrams/to-be.svg` — TO-BE diagram with four role lanes (business, lawyer, Product, counterparty).
- `docs/meetings/2026-11-24-process-as-is-to-be.md` — summary of the AS-IS / TO-BE process review session: takeaways, decisions, open tasks.
- `docs/brand/` — generated logo: full (`klauzula-logo-full.webp`) and symbol only (`klauzula-symbol.png`).
- ADR-0006 (proposed): product name **Klauzula AI**, supersedes ADR-0005.
- **Skeleton v0.2** (`app/`) per the TO-BE process: name masking after marker words (`[NAME_n]`); Polish / EU legal provision (`legal_basis`) for every rule and finding; the lawyer's "Any red flags?" decision block (ready for signing / send edits); a new version is round 2 on the same screen with risk changes; `klauzula-report-roundN` report with the decision and a list of edits for the business; 9 autotests.
- ADR-0007 (proposed): v0.2 scope per the TO-BE process.
- `docs/brand/klauzula-mark.svg` and `app/static/favicon.svg` — vector redraw of the symbol for the interface and dark theme.
- `docs/meetings/2026-11-24-step3-to-be-alignment.md` — session summary: what changed, 6 observations, tasks.

### Changed
- **All project materials translated from Russian to English** (language of the documentation is now English): `CLAUDE.md` (the language rule now says English), `README.md`, `.gitignore` comments, this CHANGELOG, all documents in `docs/` (patch version bumped: `00_overview` → 0.2.3, `01_requirements` → 0.3.2, `02_user_stories` → 0.3.1, `03_architecture` → 0.5.2, `04_ai_prompts` → 0.2.1, `05_legal_compliance` → 0.3.2, `06_playbook/_template` → 0.1.1, `06_playbook/nda` → 0.2.1, `07_research` → 0.3.1, `08_design` → 0.3.1), ADR-0000…0007 (wording only, decisions unchanged), meeting notes and the labels in `docs/diagrams/*.svg`. Polish legal terms (kara umowna, radca prawny, KC, UZNK…) and product UI strings are kept as they were.
- `docs/01_requirements.md` → 0.3.1, `docs/03_architecture.md` → 0.5.1, `docs/05_legal_compliance.md` → 0.3.1: status of FR-004 and the limits of name masking; the next step is a Polish name dictionary, not an LLM.
- The `NAME` counter in the summary now shows the number of people, not the number of mentions.
- `docs/mockups/klauzula-design.html`: row F2 and the observation about names.
- `docs/03_architecture.md` → 0.3.0: AS-IS / TO-BE processes revised — role lanes (business, lawyer, Klauzula, counterparty); the counterparty's reply goes through the business and back into the queue; the queue is about 2 days per round; in TO-BE the queue remains and shrinks indirectly; added the step "the lawyer reviews the findings against the quotes"; "PII masking" refined to "identifier masking"; new version: comparison → re-review of v2; .doc report, track changes — next step; AS-IS → TO-BE change table and v0.1 limitations.
- `docs/mockups/klauzula-design.html`: the "Process" block aligned with the new AS-IS / TO-BE.
- `docs/03_architecture.md` → 0.3.1: AS-IS — mermaid replaced with a diagram with role lanes; "NDA" → "contract"; queue ~2 days per round of edits; manual version comparison removed (the counterparty sends edits in Word track changes); "checks against practice" → "checks against the playbook from memory".
- `docs/mockups/klauzula-design.html`: the "Today" block updated with the same edits.
- `docs/03_architecture.md` → 0.4.0: TO-BE redrawn with role lanes; "Klauzula" → "Product", "NDA" → "contract"; "e-mail to the lawyer" → "assigns a task to the lawyer"; queue removed — the lawyer uploads the file to the Product straight away (the new version too); masking extended with names; analysis against the playbook and Polish legislation; the Product generates the report, the lawyer reviews it and sends the reply to the counterparty; removed the "Any red flags?" fork, the wording-edit step, the .doc report and the separate version comparison step; added TO-BE divergences from the prototype.
- `docs/mockups/klauzula-design.html`: the "With Klauzula" block updated per the new TO-BE.
- `docs/03_architecture.md` → 0.4.1: in TO-BE the "Any red flags?" fork was restored after "Reviews the report": no — to signing, yes — the lawyer edits the contract, the business sends the edits to the counterparty; added a step-by-step scenario; role and change tables updated.
- `docs/mockups/klauzula-design.html`: the red-flag fork and sending of edits by the business added to the "With Klauzula" block.
- `docs/08_design.md` → 0.2.0: the name "Klauzula AI" (ADR-0006); the old logo description ("§ in a circle") marked deprecated; new section "4. Logo": files, message, composition of the mark, prompts, checklist for commercial use, open tasks.
- ADR-0005: status changed to "superseded by ADR-0006".
- `docs/01_requirements.md` → 0.3.0: v0.2 specification by TO-BE steps — F4 "Report and lawyer's decision", F5 "New version — new round"; FR-014…017, NFR-008; FR-004 (names) Should → Must.
- `docs/02_user_stories.md` → 0.3.0: US-005 — new round; added US-009 (lawyer's decision), US-010 (business receives the edits).
- `docs/03_architecture.md` → 0.5.0: "TO-BE step → feature → v0.2 screen" table instead of a list of divergences; v0.2 components, data flow and API.
- `docs/05_legal_compliance.md` → 0.3.0: references to Polish law and their risks, the lawyer's decision, name masking.
- `docs/06_playbook/nda.md` → 0.2.0, `app/playbooks/nda_pl.json` → 0.2.0: "Legal basis" column / field.
- `docs/08_design.md` → 0.3.0: 5 mock-ups by TO-BE steps, the `--brand-ok` token, SVG logo.
- `docs/mockups/klauzula-design.html`: name Klauzula AI, new logo, mock-ups Upload → Report → Decision → Round 2 → Playbook, v0.2 specification, new observations.
- `docs/00_overview.md` → 0.2.2: name Klauzula AI, the business as report recipient, rounds.
- `README.md`: prototype v0.2, demo scenario with round 2.

### Removed
- The Compare tab and `POST /api/compare`: version comparison became round 2 in `/api/review` (ADR-0007).
- The "Word add-in" mock-up from the design pack — it is not in the TO-BE diagram; the idea remained in the observations.

## [0.4.0] — 2026-11-24
Includes the changes of the planned but unreleased release 0.3.0 (positioning, ADR-0002) and Project Step 3 (prototype Klauzula v0.1).

### Added
- Prototype **Klauzula v0.1** in `app/` (Python stdlib, no packages): DOCX/TXT upload, PII masking, NDA review against 10 playbook rules, edits with Accept/Reject, version comparison with risk changes, report export to Word/Markdown; Claude mode (`claude-opus-5-5`, structured output) — optional; 6 autotests.
- `skills/nda-review/SKILL.md` — instructions for the AI (prompt-v1).
- `docs/08_design.md` 0.1.0 — name, visual style, mock-ups; `docs/mockups/klauzula-design.html` — Step 3 design pack (process, style, 5 mock-ups, specification, observations).
- `docs/06_playbook/nda.md` 0.1.0 — NDA playbook (Poland), an example, not reviewed by a lawyer.
- ADR-0003 (contract type — NDA), ADR-0004 (prototype stack), ADR-0005 (name Klauzula) — all proposed.
- `docs/meetings/2026-11-24-step3-prototype.md` — Step 3 summary, observations and a plan of tasks in separate chats.
- `.claude/launch.json` — launching the prototype in the Claude Code preview.
- `docs/meetings/2026-11-24-positioning-poland.md`: session summary — new positioning, research conclusions, open tasks.
- ADR-0002: positioning — a tool that speeds up the lawyer's work; target country — Poland; client — companies that need to optimise the lawyer's work.
- `docs/07_research.md` → 0.3.0: section 3.4 "Poland: what lawyers say" — availability of reviews of Polish products, surveys of Polish lawyers (Supesu 2026, SET/Logit), In-House Lawyer Innovation Forum 2025, conclusions for the product.
- `docs/07_research.md`: Polish competitors for lawyers (Wolters Kluwer LEX Expert AI / Libra, Beck-Noxtua), data on the number of lawyers in Poland, buyer and user roles.

### Changed
- `docs/01_requirements.md` → 0.2.0: v0.1 specification — 5 features, FR-001…013, NFR-001…007, acceptance criteria.
- `docs/02_user_stories.md` → 0.2.0: 8 user stories.
- `docs/03_architecture.md` → 0.2.0: AS-IS / TO-BE process diagrams, components, data flow, API.
- `docs/04_ai_prompts.md` → 0.2.0: test set and prompt-v1.
- `docs/05_legal_compliance.md` → 0.2.0: masking, disclaimers, open questions.
- `docs/00_overview.md` → 0.2.1: name Klauzula and contract type NDA.
- `README.md`: instructions for running the prototype.
- `docs/07_research.md` → 0.2.0: problem, segments, arguments against, conclusions and recommendations for the Project Charter revised for the new inputs; main segment — mid-sized Polish companies with 1–5 lawyers.
- `docs/07_research.md` → 0.2.1: complaints about Juro detailed (edits in negotiations, Word formatting, reports, customisation, integrations) with links to reviews.
- `docs/AI_lawyer_Research_Step2.docx`: Word version rebuilt from `07_research.md` v0.3.0.
- `docs/00_overview.md` → 0.2.0: filled in product essence, target user, value and out of scope.

### Removed
- `docs/07_research.md`: data on SMEs without a lawyer (YouGov/LawBite, Smallpdf) — the segment is no longer a target.

## [0.2.0] — 2026-11-24
### Added
- `docs/07_research.md`: research on the problem, user segments, competitors in the EU and their reviews, arguments against the idea, source check and conclusions (Project Step 2).
- `docs/AI_lawyer_Research_Step2.docx`: the research in Word format for submission.
- `docs/meetings/2026-11-24-research-step2.md`: session summary — decisions, research conclusions, open tasks.

## [0.1.0] — 2026-11-22
### Added
- Documentation structure in `docs/` with section templates.
- Templates for ADRs, meeting notes and the contract review playbook.
- ADR-0001: record decisions in the ADR format.
- `CLAUDE.md` with the rules for documentation and versioning.
