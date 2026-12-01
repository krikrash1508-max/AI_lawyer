# 2026-12-01 — Final check before the presentation: new demo video, deck, phone download

- Participants: project author, Claude (technical writer)
- Goal: take the re-recorded demo video into the docs, check the deck and the speech against the grading criteria, find out why the .docx "does not work" on the phone, and check the Claude credit balance before 2026-12-03.

## Result
| # | Request | Result | Commit | Docs |
|---|---|---|---|---|
| 1 | New demo video in `data/private/` | `Screen Recording 2026-12-01 at 13.19.32.mov`, 2 min 15 s, not in git. Reviewed frame by frame: own NDA → round 1 (2 Red flag, 3 Review, 5 OK) → 9 edits accepted → .docx with track changes in Word (signatures kept) → **Upload new version** → round 2 (5 of 5 edits accepted, 4 of 10 clauses improved, red flags: none) → Clean .docx in Word → NotebookLM. No "Try sample version 2" after our own file — the fix works | `b439448` | `13_presentation.md` 0.3.3 |
| 2 | Clean .docx in Word | Author checked the whole file: no marks | `b439448` | session notes 2026-12-01 (demo video) |
| 3 | Deck and speech vs the 9 criteria | Criteria 1–8 covered by slides 1–10; criterion 9 open (folder link). Speaker notes in the deck = speech in the doc. Fixed: "70 automatic tests" → **73** (speech, slide 8 notes, sources table); slide 5 notes aligned (demo recording). 73 autotests pass; public demo answers 200 | `ecdc34b` | `13_presentation.md` 0.3.4, `09_grading_criteria.md` 0.1.12, deck version 25 |
| 4 | "The file does not work on the phone" | Server checked live with a phone-style form post: returns a valid .docx as an attachment. The author sees the file open "but not the right one" → most likely the iPhone preview, which does not show track changes (old and new text run together). Not a site bug | — | `09_grading_criteria.md` (this commit) |
| 5 | Claude credits: $5 topped up, ~$2 left | Only a Claude **analysis** costs money (~$0.04 per NDA, ADR-0010); downloads, Clean .docx and reports are free. A repeated sample review is free (server result cache) until the free Render server sleeps (~15 min) — then the first run costs again. $2 ≈ 40–50 analyses; the live demo needs 3–6. If credits run out, the app falls back to the rule-based check with a visible note | — | — |

## Key takeaways
- The new recording is a valid backup for the live demo; it shows our own NDA, not the sample.
- On an iPhone, a .docx with track changes must be saved ("Share → Save to Files" / "Open in Word"); the built-in preview is not a fair check. "Clean .docx" looks normal in the preview.
- Risk for the credits: slide 10 invites everyone to try it on their phone — many visitors uploading their own files could use up the balance during the session. The sample NDA is nearly free.

## Decisions
- Signatures struck through under § 7 in the round-2 view (the block moved after the new §§ 8–9; in the .docx the signatures are kept) — **left as is** before the presentation (author's decision).
- Live demo with the .docx download stays on the laptop; on a phone the teacher tries the cards and decisions.
- No extra top-up for now; check the balance on the morning of 2026-12-03.
- Status update later on 2026-12-01: demo video kept at 2:15 (not trimmed); iPhone .docx check dropped; speaker split and time limit confirmed by the team; presentation added to the project folder, Drive upload and sharing in progress.

## Tasks
- [x] ~~Trim the desktop frames at the start and end of the demo video~~ — cancelled: video kept as is, 2:15 (team decision 2026-12-01)
- [x] ~~On the iPhone: tracked .docx → "Share → Open in Word" / "Save to Files"~~ — cancelled: left as is (author's decision 2026-12-01)
- [ ] Check the Claude balance in the Anthropic Console; top up if < $1 — Kristina — morning of 2026-12-03
- [ ] Do not run own files in Claude mode before the presentation (sample NDA only) — team — to 2026-12-03
- [x] (uploaded 2026-12-01, link on slide 10) Google Drive folder: materials of all steps, Project Charter, diagrams, promo image, cross-testing notes, demo video, slides PDF / PPTX; link on slide 10 instead of `[folder link]` — team — before 2026-12-03
- [ ] Share the deck and the folder; check from an outside account — team — before 2026-12-03
- [x] Confirm the speaker split and the talk time limit — team — confirmed 2026-12-01
- [x] Release 0.9.1 (tag `v0.9.1`); then slide 8 speech "eight releases" → "nine" — Kristina — before 2026-12-03
