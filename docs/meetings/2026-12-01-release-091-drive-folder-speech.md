# 2026-12-01 — Release 0.9.1, Google Drive folder, speech .docx, slide 9

- Participants: project author, Claude (technical writer)
- Goal: close the last tasks before the presentation on 2026-12-03 — release 0.9.1, project folder in Google Drive, slide fixes, speech as a Word file.

## Result
| # | Request | Result | Commit | Docs |
|---|---|---|---|---|
| 1 | What is left to do | Open tasks collected from the CHANGELOG, session notes and the `09` checklist | — | — |
| 2 | Release 0.9.1 | 73 autotests pass; CHANGELOG Unreleased → `[0.9.1] — 2026-12-01`; slide 8 speech "eight releases" → "nine" (doc and deck notes); tag `v0.9.1`; pushed | `0eaa7c4` | `13_presentation.md` 0.4.1 |
| 3 | Team status | Speaker split and time limit confirmed; demo video kept at 2:15; iPhone .docx check dropped; presentation added to the folder | `e45482c` | `09_grading_criteria.md` 0.1.16 |
| 4 | Drive folder link | Folder uploaded and shared by link; link on slide 10 (instead of `[folder link]`) and in "Links" of the main folder document (rebuilt: also the 5 mock-up screens) | `2f00742` | `09_grading_criteria.md` 0.1.17, `13_presentation.md` 0.4.2 |
| 5 | Cover blank in the Drive preview of the .pptx | Cause: the cover image was WebP, which Drive does not show inside a .pptx. Cover → PNG; AS-IS / TO-BE on slide 4 SVG → PNG (same images) | `ed49ba8` | CHANGELOG |
| 6 | Speech as .docx | `data/private/Klauzula_AI_Speech.docx` (not in git): speaker table + speech for slides 1–10, built from `13_presentation.md` | — | — |
| 7 | Slide 9 speech unclear | Rewritten in simpler words with 1–2 examples per MoSCoW group; "Step 4" → "our project plan"; ≈ 1:20; slide text unchanged | `376b5f8` | `13_presentation.md` 0.4.3 → 0.4.4 (§1 marked confirmed) |
| 8 | Questions | "Step 4" = course step 4 (building plan); "MVP for NDAs" = first working version, NDAs only; poisoned NDA — T1 personal data after the parties, T2 penalty + indemnity and T3 injection in clause 5 (as in `11_security_testing.md` §2) | — | — |

## Key takeaways
- A .pptx exported from the deck must use PNG / JPEG images: WebP (and possibly SVG) shows as a broken image in the Google Drive preview.
- "Two of the 13 Must tasks only partly" stays in the slide 9 speech so the talk does not claim more than `10_building_plan.md` shows.

## Decisions
- Demo video kept at 2:15 (not trimmed to 1–2 min) — team.
- iPhone check of the tracked .docx dropped — author.
- Speaker split (`13_presentation.md` §1) and time limit confirmed — team.
- Slide 9: only the speech changes, the slide stays as it is — author.
- Author: project work finished on 2026-12-01; only presentation-day tasks remain.

## Tasks
- [ ] Re-export the deck to PPTX (new cover, slide 10 link, slide 8–9 notes) and replace the file in Drive ("Manage versions") — Kristina — 2026-12-02
- [ ] Replace `00_Klauzula_AI_Project_Folder.docx` in Drive with the rebuilt version — Kristina — 2026-12-02
- [ ] Open the folder link in a private window (no sign-in) — team — 2026-12-02
- [ ] Share the deck from its Share menu if it is shown by link — Maria / Kristina — 2026-12-02
- [ ] Give speakers the new speech .docx (slide 9 changed) — Kristina — 2026-12-02
- [ ] Check the Claude balance; top up if < $1; open the demo 2–3 min before the talk — Kristina — 2026-12-03
- [ ] After the course: W1 (names only next to signatures), NFR-002 (EU processing), `owner: TBD` in 28 doc headers
