# 2026-12-01 — Cross-testing with another group, fixes, release 0.9.0, presentation and speech

- Participants: project author, Claude (technical writer)
- Goal: record the cross-testing feedback from another course group, fix what it found, release, and prepare the slides and speech for the final presentation on 2026-12-03.

## Result
| # | Request | Change | Commit | Docs |
|---|---|---|---|---|
| 1 | Record the other group's feedback (Word file, kept in `data/private/`) | Tester 1 comments verbatim, each checked in the code; fixes A–D proposed | `f674323` | `12_cross_testing.md` 0.2.0 |
| 2 | Make fixes A–D | **A** round N+1 remembers round N (FR-027, `app/engine/rounds.py`): "Our requested edits" with status per edit, rejected edits stay rejected, a clause deleted at our request is not reported missing; **B** "Yes — prepare edits…" + nothing is sent automatically; **C** "Accept as it is"; **D** hint why Claude's edit differs from the playbook wording | `edd029f`, merge `a5337cc` | `01_requirements.md` 0.12.0, `03_architecture.md` 0.14.0, `12_cross_testing.md` 0.3.0 |
| 3 | Commit and deploy | Merged into `main`, deployed to Render, round 2 checked live in Claude mode | `680698a` | `12_cross_testing.md` 0.3.1 |
| 4 | Release 0.9.0 | CHANGELOG `[0.9.0] — 2026-12-01`, tag `v0.9.0`; M7 Testing ✅ | `3fae276` | `CHANGELOG.md`, `10_building_plan.md` 0.2.2 |
| 5 | Slides and speech | 10-slide deck (Claude artifact, private: https://claude.ai/artifact/CJzqiN23nCprdc8RqHSobT), speech for 5 speakers in the speaker notes and in the docs | this commit | **new** `13_presentation.md` 0.1.0 |
| 6 | Check the deck against the criteria | Gaps found: no app screenshots, text-heavy slides, no hand-over Umay → Maria, NotebookLM story missing | — | — |
| 7 | Team comments on the deck (7 points) | AS-IS / TO-BE diagrams on slide 4; 4 app screenshots (card, round 2, phone); short demo part — the teacher tests it live; NotebookLM tied to the product (slide 6); MoSCoW (slide 9), milestones M3–M7 (slide 8), RACI (slide 10); no source notes in the footers; course steps → slides table | this commit | `13_presentation.md` 0.2.0, `09_grading_criteria.md` 0.1.11 |

Autotests: 67 → **70**, all pass. Project version: **0.9.0** (presentation docs are in Unreleased).

## Key takeaways
- The cross-test found a real problem we had not seen: each round started from zero. The fix is the strongest of the "3 most important corrections" (criterion 5).
- The tester understood the purpose without help and liked the phone version; they also checked their test with Claude.
- Diagrams (AS-IS / TO-BE) have small text on a slide — readable on a screen, weak on a projector; full diagrams go to the folder.
- Screenshots from the built-in browser are 800 px wide (phone: 780×1688) — fine on a slide at that size, not for full-screen use.
- Not every course step was visible in the deck: Step 4 (MoSCoW, milestones, RACI) and the Step 3 brand story were missing — now added. Step 1 Project Charter is still not in the repository.

## Decisions
- All four cross-testing fixes (A–D) made before the presentation.
- Released 0.9.0 after the fixes were checked live.
- Kristina does not read a demo script: the teacher tests the product live; the notes keep only a click list and a backup.
- No source notes in the slide footers (team edit in the deck).
- Speaker split in `13_presentation.md` is a proposal — the team confirms it.
- The deck stays at 10 slides: MoSCoW, milestones and RACI go onto existing slides.

## Tasks
- [x] Confirm the speaker split and read the speech aloud once each — team — 2026-12-02
- [x] Check the time limit of the talk; if 10 min, shorten slide 3 and the demo — Maria — 2026-12-02
- [ ] Find the Project Charter (Step 1) and put it in the folder — team — 2026-12-02
- [ ] Replace `[folder link]` on slide 10, share the deck with the group (Share menu), export PDF / PPTX to the folder — Maria — 2026-12-02
- [ ] Put the AS-IS / TO-BE diagrams (full size) and `12_cross_testing.md` into the folder — Maria — 2026-12-02
- [x] Demo recording 1–2 min (backup) — Kristina — 2026-12-02
- [ ] Open the demo 2–3 min before the talk (free server sleeps) — Kristina — 2026-12-03
- [ ] Check the downloaded .docx with track changes in Word — Kristina
- [ ] `owner: TBD` in document headers → names from RACI — Claude — before the folder
- [ ] W1 signature-only names; NFR-002 EU processing — after the presentation
