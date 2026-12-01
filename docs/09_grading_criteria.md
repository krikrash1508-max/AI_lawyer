---
title: Final presentation — requirements and grading criteria
version: 0.1.17
status: draft
owner: Kristina Kogay
updated: 2026-12-01
---

# Final presentation — requirements and grading criteria

Source: course instructor's message "Group project – all requirements and grading criteria for the final presentation" (course "Generative AI for Managers [2026]"), copied 2026-11-30.
This file is the checklist for the **presentation**, the **speech** and the **project folder** (Google Drive).

## 1. Key facts

| Item | Value |
|---|---|
| Date | **2026-12-03**, final on-campus session |
| Total | **384 points** |
| Track | Startup (Klauzula AI) |
| Slides | **≤ 10**, made in an AI tool, editable until the last minute |
| Final deadline for all steps | end of semester |
| Steps 1–3 | max points automatically (course switch), but their files **must be in the folder** |

## 2. What the presentation must explain

1. The problem and who has it, with the key conclusions from research.
2. What the solution is and how it works, with a process diagram.
3. What role AI plays and what knowledge it relies on.
4. What the tests taught us and what we changed.
5. How the solution could be developed further or implemented.

Plus a **live demo** of the working solution.

## 3. Grading criteria

| # | Criterion | Pts | What is checked |
|---|---|---|---|
| 1 | Working solution and demo | 100 | Permanent link; works on another computer **and on a phone**; live demo of main features end-to-end. Fewer features that work > more that fail. |
| 2 | Problem, users and research | 50 | Clear problem and target user; real insights, verified sources, conclusions that shaped the solution. |
| 3 | How the solution works | 50 | Process diagram: which steps AI does, where a human checks/approves. (Before/after — required for the organisation track only.) |
| 4 | Instructions, knowledge base and security | 60 | AI instructions: role, context, answer format, few-shot examples. NotebookLM base with materials chosen for a reason + how the solution uses them. How we tried to break it and what restrictions we added. |
| 5 | Testing and iteration | 50 | Lessons from cross-testing with another group; the **3 most important corrections**; how it changed from v0.1 to final. |
| 6 | Further development | 20 | Realistic development / implementation idea. |
| 7 | Style and aesthetics | 30 | Consistent identity (name, colours, style from step 3) in app **and** slides; visuals instead of text; storytelling; confident delivery. |
| 8 | Teamwork | 10 | Every member presents a part; smooth handovers. |
| 9 | Submission and project folder | 14 | Links to solution, presentation, folder submitted and open to outsiders. Folder understandable in a few minutes; materials from all steps + Napkin diagram, promotional image, cross-testing notes, 1–2 min demo recording. |
|  | **Total** | **384** | |

## 4. Readiness map (as of 2026-11-30, end of day)

✅ ready · 🟡 partly / needs packaging for slides · ❌ missing

| # | What we have | Status | Gap |
|---|---|---|---|
| 1 | Public demo https://klauzula-ai.onrender.com (ADR-0008); v0.7.0 + unreleased 0.8.0 features | 🟡 | Phone test not recorded; free instance sleeps — open 2–3 min before; demo script |
| 2 | `docs/07_research.md`, `docs/00_overview.md`, ADR-0002 (Poland, in-house lawyers) | 🟡 | 1 slide: problem + user + 3 conclusions with sources |
| 3 | `docs/diagrams/as-is.svg`, `to-be.svg`, `docs/03_architecture.md` | 🟡 | Mark AI steps vs. lawyer approval on the diagram. No separate Napkin diagram — team decision 2026-11-30: AS-IS / TO-BE are our process diagrams (see criterion 9) |
| 4 | `skills/nda-review/SKILL.md` (prompt-v4.4, examples), `docs/04_ai_prompts.md`, `docs/rag/` (NotebookLM, BM25), `docs/05_legal_compliance.md` (masking, limits), **`11_security_testing.md`** (poisoned NDA: injection ignored and reported, 9 weak spots, 8 fixed — only W1 open) | ✅ | Pack into 2 slides: AI instructions + knowledge base; "how we tried to break it" |
| 5 | Prompt history v1 → v4.4, meeting notes, CHANGELOG, security-test fixes W5–W9 | 🟡 | **Cross-testing** 🟡 — run 2026-12-01 with another group (`12_cross_testing.md` 0.2.0): main problem — round 2 forgets round 1 decisions; fixes A–D proposed; candidate correction: observations outside the playbook had no edit field → made editable with "Accept edit" (FR-024); pick top-3; v0.1 vs final screenshots |
| 6 | Slide 9: MoSCoW + 4-phase roadmap (now → make it safe → paid pilot → grow), source `10_building_plan.md` §4 | ✅ | Time-saving target and price are hypotheses — team may add figures |
| 7 | Brand `docs/brand/`, `docs/08_design.md`, mock-ups | 🟡 | Slides in the same colours/fonts; promotional image ✅ (`docs/brand/klauzula-promo-16x9.webp`, `-1x1.webp`) |
| 8 | — | 🟡 | Speech split — decided by the team |
| 9 | Git repo; Step 4 in `10_building_plan.md`; folder assembled locally (`data/private/drive_folder/`, 2026-12-01) | 🟡 | Folder not yet in Google Drive (missing: slides PDF / PPTX); RACI with names and roles ✅ (`10_building_plan.md` 0.2.0); AS-IS / TO-BE diagrams instead of a Napkin diagram (team decision 2026-11-30 — ⚠ criterion 9 names a Napkin diagram, some points may be lost); promo image ✅, cross-testing notes; demo recording 1–2 min — Kristina records |

## 5. Before 2026-12-03 — checklist

Status 2026-12-01, end of day.

- [ ] Solution, presentation and folder links open from another (non-group) account.
- [x] Solution tested on a phone — cross-test tester on a phone (`12_cross_testing.md`); slide 10 has a phone screenshot. .docx download: the server returns a valid file to a phone-style request (checked 2026-12-01); the iPhone preview does not show track changes — save it ("Share → Save to Files" / "Open in Word") to check.
- [x] Demo recording ready as a backup — `data/private/Screen Recording 2026-12-01 at 13.19.32.mov`, 2 min 15 s — kept as is, not trimmed (team decision 2026-12-01; the criterion asks 1–2 min — small risk).
- [x] Decided who presents which part — split in `13_presentation.md` confirmed by the team (2026-12-01).
- [x] Live demo script and timing (`13_presentation.md`, slide 5); open the demo 2–3 min before.
- [x] Roadmap slide (slide 9) and v0.1 → v0.9 (slide 8: round-2 screenshot, milestones, v0.1 → v0.9 in the speech).
- [x] Project Charter (Step 1) in the folder — the original file was not found; the 5 charter questions are answered in section 2 of the folder document (2026-12-01).
- [x] NFR-002 (Claude API region) named as a known limitation — slide 9 speech ("Today Claude does not promise that the data stays in the EU").
- [x] Google Drive folder uploaded (2026-12-01): https://drive.google.com/drive/folders/1JYymHelLfb3Q48JHiCLLFMuEETqoR7PQ?usp=share_link — main document `00_Klauzula_AI_Project_Folder.docx` (sections 1–16, folder link in "Links") + Research, AS-IS / TO-BE, mock-ups, logos, promo images, demo recording, presentation .pptx; link on slide 10. Local copy: `data/private/drive_folder/` (not in git). To do: replace the main document and the .pptx in Drive with the latest versions; check from an outside account.
- [x] Time limit for the talk — confirmed by the team (2026-12-01); the plan is ≈ 11–12 min.
