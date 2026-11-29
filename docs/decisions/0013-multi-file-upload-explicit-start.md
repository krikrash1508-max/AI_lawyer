# ADR-0013: Contract and annexes in one upload; analysis starts only on a button

- Status: accepted
- Date: 2026-11-29

## Context
In v0.2 the lawyer chooses **one** file and the review starts as soon as it is chosen (FR-001). Real NDAs often come as several files: the main text plus annexes (list of confidential information, personal data processing clause, list of authorised persons). The lawyer has to merge them by hand, and cannot check that the files were read before the review starts. A review in Claude mode also counts against the daily limit (ADR-0010), so starting it by mistake costs the visitor a review.

## Options considered
1. **Separate contracts.** Each file is its own review and report; the lawyer switches between them. Every file uses one Claude review; it breaks "one review = one mutual NDA" (ADR-0011) into a batch mode.
2. **One contract made of several files.** The first file is the main contract, the others are its annexes; they are reviewed together as one contract in one round.
3. **Keep one file**, add only the explicit start button.

## Decision
**Option 2**, plus an explicit **"Start analysis"** button for every upload (round 1 and new versions).
- Up to **10 files**, **5 MB in total**, `.docx` / `.txt` / `.md`. The first file in the list is the main contract; any file can be made the main one.
- Each file is checked right away by `POST /api/parse` (read and split into clauses — no masking, no LLM, nothing stored, only counts are returned). The list shows a status per file: *Checking* → *Uploaded · N clauses* or *Error: reason*. A file can be removed.
- "Start analysis" is active only when at least one file is uploaded and none is still being checked; files with errors are not sent.
- `POST /api/review` accepts `files: [{file_b64, filename}]`. All files are masked together (the same name gets the same placeholder in every file), then split into clauses. Annex clauses get the prefix `A<n>`: annex 1 § 3 → `A1.3`, annex 1 text before the first heading → `A1`. Every clause carries `file` — the name of its source file.
- Pasted text and "Try the sample NDA" stay one-click: the button itself is the explicit start.

## Consequences
- Easier: the lawyer sees that every file was read before the review; one Claude review covers the whole contract; annex clauses are highlighted and quoted like the main text.
- Harder: round-to-round comparison (FR-009) matches clauses by `ref`, so annexes must be uploaded in the same order in every round; a reordered or new annex shows as removed / added clauses.
- Playbook rules search all clauses; the main contract comes first, so a rule matches it before an annex.
- One more request per file (`/api/parse`); the text crosses to the server twice, still without being stored (NFR-001).
- Affected documents: `01_requirements.md` (FR-001, FR-021, FR-022), `02_user_stories.md`, `03_architecture.md` (API, sequence), `08_design.md` (Upload screen).
