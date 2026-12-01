# 2026-12-01 — Demo video review: "Try sample version 2" and "Clean .docx" fixes

- Participants: project author, Claude (technical writer)
- Goal: review the demo recording (3 min 14 s, kept in `data/private/`, not in git), fix what it showed, and align the docs and the demo script before the presentation on 2026-12-03.

## Result
| # | Request | Change | Commit | Docs |
|---|---|---|---|---|
| 1 | Review the demo video | Round 1 on our own NDA, the NotebookLM link, the tracked .docx (signatures kept) and the round-2 .docx all work. **Bug:** "Try sample version 2" after our own contract loaded a different contract, so round 2 showed "9 of 9 clauses changed" and the whole text struck through | — | — |
| 2 | Fix the sample button | "Try sample version N" shown only while the negotiation is the sample one; after our own contract only **Upload new version**. Checked locally (sample rounds 1 → 2 → 3, pasted text) and live in Claude mode | `72798ca`, merge `3eaeadc` | `CHANGELOG.md` |
| 3 | How to run round 2 on our own contract | Round 1 → "Yes — prepare edits…" → **Upload new version** with the counterparty's version (e.g. the downloaded .docx with track changes); a ready file: `data/private/Reciprocal_NDA_EN_demonstration_of_checking-tracked.docx` | — | — |
| 4 | Check the text, slides and diagrams against the fix | Unchanged: slide 5 live-demo clicks, slides, AS-IS / TO-BE diagrams, cross-testing scenario (all use the sample NDA or "new version — back to review"). Updated: script to re-record the demo video, note for a teacher's own contract; design note; README (round 2 for your own contract, button "prepare edits") | `ab16370` | `13_presentation.md` 0.3.2, `08_design.md` 0.7.2, `README.md` |
| 5 | "Clean .docx" still showed changes in round 2 | The uploaded file's own track changes were kept. Now the clean copy accepts them all (like Word's "Accept All Changes"); the tracked copy keeps them. Checked on our real file locally and live on a sample file (29 marks → 0) | `07ffeb5`, merge `56d168e` | `CHANGELOG.md` |

Autotests: 72 → **73**, all pass. Project version: **0.9.0** (all changes in Unreleased). Everything pushed to GitHub and live on Render.

## Key takeaways
- Round 2 needs a second version **of the same contract**. The built-in sample has its own versions; for our own file the counterparty's version is uploaded.
- A .docx sent back by the counterparty usually carries track changes. The review reads them as accepted, so the clean copy must do the same.
- The demo recording is the backup for the live demo: it has to match the current behaviour.

## Decisions
- "Try sample version N" only after the sample NDA (round 1 = sample v1, round 2 = sample v2).
- "Clean .docx" = all tracked changes of the uploaded file accepted + our accepted edits, no revision marks.
- Live demo (slide 5) stays on the sample NDA path.

## Tasks
- [x] Re-record the demo video (script: `13_presentation.md`, section 2) — Kristina — done 2026-12-01: `data/private/Screen Recording 2026-12-01 at 13.19.32.mov`, 2 min 15 s, own-file path, round 2 correct
- [x] Open a round-2 "Clean .docx" in Word and check there are no marks — Kristina — done 2026-12-01: whole file checked, no marks
- [ ] Release 0.9.1 (CHANGELOG Unreleased → version, tag `v0.9.1`) — Kristina — before 2026-12-03
