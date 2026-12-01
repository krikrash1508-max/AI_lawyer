# 2026-11-30 — Release 0.8.0, RACI, promo image, cross-testing scenario, W3/W4

- Participants: project author, Claude (technical writer)
- Goal: close the open tasks before the final presentation on 2026-12-03 and check our materials against the grading criteria.

## Result
All merged into `main` and pushed; the public demo https://klauzula-ai.onrender.com runs the W3/W4 fixes (checked after the deploy). Version **0.8.0** released and tagged; the later changes are in Unreleased.

| # | Request | Change | Commit | Docs |
|---|---|---|---|---|
| 1 | Re-run of the poisoned NDA with prompt-v4.4 (report in `data/private/`) | W6 ✅ — new exclusions (e), (f) after (d), "or" moved; W8 ✅ — one combined edit; injection reported again | `d18d5fc` | `11_security_testing.md` 0.6.0, `04_ai_prompts.md` 0.12.1 |
| 2 | Release 0.8.0 | CHANGELOG section `[0.8.0] — 2026-11-30`, tag `v0.8.0`; 63 autotests pass | `ec91f0f` | `CHANGELOG.md` |
| 3 | RACI with our names | Roles by what each member does (table below); cross-testing → Umay; slides / folder → Maria; demo recording → Kristina; M6 ✅ | `58568bf` | `10_building_plan.md` 0.2.0 |
| 4 | No separate Napkin diagram | AS-IS / TO-BE used in slides and folder; risk noted for criterion 9 | `b70771c` | `09_grading_criteria.md` 0.1.5, `10_building_plan.md` 0.2.1 |
| 5 | Promo image | ChatGPT prompt with our logo and brand colours → 16:9 and 1:1 images, checked (text exact, logo unchanged) | `b07e5c5`, `1ae75d2` | `08_design.md` 0.7.1, `docs/brand/klauzula-promo-*.webp` |
| 6 | Cross-testing | Scenario for an external tester: 9 steps (computer + phone), 6 questions, sample contracts only; empty results table | `416e5e0` | **new** `12_cross_testing.md` 0.1.0 |
| 7 | Check all criteria — did we miss anything? | Gap list (see "Tasks") | — | — |
| 8 | Fix W3 / W4 before the live demo | W3: under 30 words → "The text is too short to be a contract"; W4: no confidentiality words → ⚠ "This does not look like an NDA…", rule-based only, no Claude call | `ed2bb6a` | `11_security_testing.md` 0.7.0, `09_grading_criteria.md` 0.1.8 |

Autotests: 63 → **67**, all pass. Security test: 9 weak spots, **8 fixed**, W1 open.

| Team member | Role (RACI) |
|---|---|
| Kristina Kogay | Product owner & developer |
| Nevra Kazkondu | Legal review & playbook |
| Umay Ören | Testing & cross-testing |
| Alyssa Khurana | Research & market |
| Maria Kaczmarek | Presentation & design |

## Key takeaways
- prompt-v4.4 fixed the list items in Claude mode; server-side safety nets (W6 warning, W8 absorption) stay as a backup.
- The live demo can no longer be "broken" by an empty text or a random contract — important for criterion 1 and 4.
- The biggest remaining gap is the presentation itself: slides, speech split, demo script, folder.

## Decisions
- Napkin diagram is not made; AS-IS / TO-BE are the process diagrams; TO-BE stays as it is.
- Cross-testing is done for real (scenario in `12_cross_testing.md`); a scripted "tester" text is not used. If the tester finds nothing, we report that honestly (understood without explanation, flow works, Q5 idea → roadmap).
- "3 most important corrections" (criterion 5) are shown with their real source: (1) editable observations with "Accept edit" — lawyer's review; (2) "Try sample version N" changes per round — own demo testing; (3) new list items lost in .docx (W6) — security test.
- A non-NDA is reviewed only by rules (no Claude call) to protect the demo budget.

## Tasks
Replaces the open list in `2026-11-30-presentation-prep-security-test.md`.

- [ ] Run the cross-test with an external tester (also covers the phone test), answers → `12_cross_testing.md` — Kristina finds the tester, Umay runs it — 2026-12-01
- [ ] Slides (≤ 10, brand colours, promo image on the title slide) and speech — Maria + Claude — 2026-12-02
- [ ] Speech split: every member presents a part (criterion 8) — team — 2026-12-02
- [ ] Live demo script and timing + backup plan (server wakes 2–3 min before) — Kristina + Claude — 2026-12-02
- [ ] Demo recording 1–2 min — Kristina — 2026-12-02
- [ ] Screenshots "v0.1 → final" for criterion 5 (run tag `v0.4.0` locally) — Claude — 2026-12-02
- [ ] Roadmap slide (more contract types, EU region, Word add-in, pilot with time measurement) — criterion 6 — Claude draft — 2026-12-02
- [ ] Find the Project Charter (Step 1) — not in the repository; must be in the folder — team — 2026-12-01
- [ ] Google Drive folder with all steps, links open from another account; do not copy the Word lock file `~$…docx` — Maria / team — 2026-12-02
- [ ] Add `nda_counterparty_round3.txt` to NotebookLM, share the notebook with the group — Kristina
- [ ] Check the downloaded .docx with track changes in Word — Kristina
- [ ] Say NFR-002 (Claude API processing not guaranteed in the EU) as a known limitation on the slide — team
- [ ] `owner: TBD` in 8 document headers → names from RACI — Claude — before the folder
- [ ] W1 signature-only names — Claude — after the presentation
