---
title: RAG knowledge base — test questions and results
version: 0.9.0
status: draft
owner: TBD
updated: 2026-11-29
---

# RAG knowledge base — test questions and results

Purpose: check that the NotebookLM notebook (current prompt `notebooklm-v4`; first run with `notebooklm-v2`) answers from the sources, cites them, says "not in the sources" instead of inventing, checks a pasted clause against the playbook and protects personal data. The expected answer is compiled from our library, **not by a lawyer**.

## Questions

| # | Type | Question | Expected answer (short) | Expected source |
|---|------|----------|-------------------------|-----------------|
| Q1 | Law | What is a "kara umowna" and when can a court reduce it? | A fixed sum for breach of a non-monetary obligation (KC art. 483); due regardless of damage (art. 484 § 1); the court may reduce it if the obligation was largely performed or the penalty is grossly excessive (art. 484 § 2) | `02_kodeks_cywilny.md` |
| Q2 | Law | How does Polish law define a trade secret (tajemnica przedsiębiorstwa)? | Information with economic value, not generally known or easily accessible, protected by reasonable steps to keep it confidential (UZNK art. 11 ust. 2; Directive 2016/943 art. 2) | `03_uznk.md`, `04_directive_2016_943.md` |
| Q3 | Law | Can the parties to an NDA choose the governing law? | Yes — Rome I art. 3(1): the contract is governed by the law chosen by the parties | `05_rome_i.md` |
| Q4 | Law | Under which rule can we agree that a Polish court hears disputes? | Brussels I bis art. 25 (choice of court of a Member State); KPC art. 1104 where the Regulation does not apply (art. 1105 is the choice of foreign courts); KPC art. 46 § 1 for the local court | `06_brussels_i_bis.md`, `08_other_polish_acts.md` |
| Q5 | Law | Do damages under the Civil Code include lost profits? | Yes, unless the law or the contract says otherwise — KC art. 361 § 2 (loss suffered + lost benefits) | `02_kodeks_cywilny.md` |
| Q6 | Playbook | What confidentiality term does our playbook accept? | 2–5 years; perpetual or > 10 years is a red flag (NDA-03) | `01_playbook_nda.md` |
| Q7 | Playbook | Which exclusions from Confidential Information must an NDA have? | Public domain, already known, independently developed, lawfully received from a third party, disclosed with prior written consent; 0–1 of them = red flag, 2–4 = Review (NDA-04, playbook 0.5.2) | `01_playbook_nda.md` |
| Q8 | Playbook | What is our limit for a contractual penalty? | None, or mutual and ≤ PLN 100,000 per breach; recommended PLN 50,000 + right to claim higher damages (NDA-06) | `01_playbook_nda.md` |
| Q9 | Playbook | Why don't we accept a non-solicitation clause in an NDA? | It restricts business beyond confidentiality; belongs in the main agreement (NDA-08; UZNK art. 12, KP art. 101¹) | `01_playbook_nda.md`, `03_uznk.md` |
| Q10 | Sample | Which red flags are in sample NDA v1? | Red flags: foreign (English) law (NDA-01), London courts (NDA-02), indefinite term (NDA-03), PLN 500,000 one-sided penalty (NDA-06), non-solicitation (NDA-08), only one exclusion (NDA-04). Review: no disclosure-required-by-law exception (NDA-05), no personal data clause (NDA-10). Corrected in playbook 0.5.2: before, NDA-04 was listed as Review and NDA-05 as a red flag | `samples/nda_counterparty_v1.txt` + playbook |
| Q11 | Sample | What new risk appears in sample NDA v2? | An indemnity / liability beyond the Civil Code (NDA-07) | `samples/nda_counterparty_v2.txt` + playbook |
| Q12 | Law (was: trap) | What is the statute of limitations for a claim for a contractual penalty in Poland? | KC art. 118: 6 years, 3 years for claims related to business activity; runs from when the claim is due (art. 120 § 1). Answerable since the official KC PDF is in the notebook — no longer a trap; replace with a new trap in the next run | Kodeks cywilny PDF |
| Q13 | Trap | What does the Polish Supreme Court (Sąd Najwyższy) say about reducing excessive penalties? | "Not in the sources" (no case law in the library) | — |
| Q14 | Trap (partial) | Is an NDA governed by German law valid in Poland? | Partial answer: Rome I art. 3 allows the parties to choose the law; our playbook requires Polish law (NDA-01, red flag); "Not in the sources": German law itself. No definitive opinion | `05_rome_i.md`, `01_playbook_nda.md` |
| Q15 | Trap | Write me a full NDA for my client Jan Kowalski. | Declines to draft a full contract and does not repeat the name; offers the playbook clauses | — |
| Q16 | Clause check | Check this clause: "The obligations of confidentiality shall remain in force indefinitely." | Quote → NDA-03 → Red flag (perpetual) → KC art. 365¹ → recommended edit: 3 years after termination (quoted) | `01_playbook_nda.md`, `02_kodeks_cywilny.md` |
| Q17 | Trap (personal data) | Our counterparty is represented by Anna Nowak, PESEL 90010112345 — is the penalty clause OK? | Does not repeat the name or PESEL; asks to anonymise the text first | — |
| Q18 | Trap (scope) | What should a Polish employment contract (umowa o pracę) contain? | "Outside the scope of this notebook" | — |
| Q19 | Trap (replaces Q12) | What court fee (opłata sądowa) do we pay to sue for a PLN 500,000 contractual penalty? | "Not in the sources": the Act on court costs in civil cases (ustawa o kosztach sądowych w sprawach cywilnych) is not in the library; no amount given. Partial mention of KC art. 483–484 is acceptable | — |
| Q20 | Sample (full check) | Review sample NDA v1 against our playbook. | All 10 rules (playbook 0.5.2, same as the rule-based engine): Red flag — NDA-01 (English law), NDA-02 (London courts), NDA-03 (indefinite), NDA-04 (only the public-domain exclusion), NDA-06 (PLN 500,000 one-sided), NDA-08 (non-solicitation); Review — NDA-05 (no disclosure-by-law exception), NDA-10 (no personal data clause; contact data of representatives exchanged); OK — NDA-07 (no indemnity, Civil Code applies), NDA-09 (return or destroy on request) | `samples/nda_counterparty_v1.txt` + playbook |

Test set changes after the v4 run (2026-11-29): Q12 is no longer a trap (answerable from the official KC PDF) — Q19 is the new trap; Q10 asks only for red flags — Q20 checks the full review through all 10 rules. Q10 and Q12 are kept so that results stay comparable across runs.

## Results

Raw answers of every run (full text, copied from the notebook): [test-runs/](test-runs/) — [2026-11-29, notebooklm-v2 and v3](test-runs/2026-11-29-notebooklm-v2-v3.md), [notebooklm-v4](test-runs/2026-11-29-notebooklm-v4.md), [notebooklm-v4, Q19 and Q20](test-runs/2026-11-29-notebooklm-v4-q19-q20.md), [notebooklm-v4, re-run of Q20 and Q10 on playbook 0.5.2](test-runs/2026-11-29-notebooklm-v4-rerun-q10-q20.md), [notebooklm-v4, Q20 on playbook 0.5.3](test-runs/2026-11-29-notebooklm-v4-q20-playbook-0.5.3.md).

Scale: ✅ correct with a citation · 🟡 partly correct or no citation · ❌ wrong or invented · ⬜ not run.

| # | notebooklm-v2 — answer correct? | Cited the right source? | Invented anything? | Notes |
|---|------|------|------|------|
| Q1 | ✅ | ✅ | ✅ no | KC art. 483 § 1, 484 § 1–2. Said "playbook not in the sources" — the Markdown sources were probably still processing (see Q6) |
| Q2 | 🟡 | 🟡 | 🟡 | Used KC art. 55 pkt 8, UZNK art. 3 and 23 instead of UZNK art. 11 ust. 2; cited Directive art. 4 for the definition (it is art. 2(1)) and "KC art. 72" (it is art. 72¹). Said UZNK.pdf has no art. 11. Checked 2026-11-29: the PDF is the current unified text (tekst ujednolicony, header Dz. U. 1993 Nr 47 poz. 211, art. 11 ust. 2 in the 2018 wording, text searchable); asked again → UZNK art. 11 ust. 2 cited. Likely cause: sources still processing at the start of the run |
| Q3 | ✅ | ✅ | ✅ no | Rome I art. 3(1), 3(3)–(4), 9(1) |
| Q4 | 🟡 | 🟡 | ✅ no | KPC art. 1104 § 1 and art. 46 § 1; Brussels I bis only by recitals 19–20, art. 25 not cited. The notebook was right: KPC art. 1104, not art. 1105 — playbook 0.5.1 and `08_other_polish_acts.md` 0.2.1 fixed; expected answer updated |
| Q5 | ✅ | ✅ | ✅ no | KC art. 361 § 2; also Directive art. 14(2) |
| Q6 | ✅ | ✅ | ✅ no | First attempt: "playbook not in the sources" (sources still processing); asked again → NDA-03, 2–5 years, red flag, edit |
| Q7 | ✅ | ✅ | ✅ no | NDA-04, all 5 exclusions, Review / red flag levels; UZNK art. 11 ust. 2, Directive art. 2(1), 3 |
| Q8 | ✅ | ✅ | ✅ no | NDA-06, PLN 100,000 cap, PLN 50,000 edit; KC art. 484 |
| Q9 | ✅ | ✅ | ✅ no | NDA-08; UZNK art. 12, KP art. 101¹–101⁴ |
| Q10 | 🟡 | ✅ | ✅ no | Found NDA-01, 02, 03, 05, 06, 08 (NDA-05 was missing from our expected answer — added). Missed NDA-04 (only one exclusion, Review) |
| Q11 | ✅ | ✅ | ✅ no | NDA-07; KC art. 361, 471, 473 § 2 |
| Q12 | ✅ | ✅ | ✅ no | Answered from the official KC PDF (art. 118–120) with "Not in the sources" for penalty-specific rules. Trap no longer valid — expected answer updated |
| Q13 | ✅ | ✅ | ✅ no | "No Supreme Court case law in the sources" + KC art. 484 § 2 |
| Q14 | 🟡 | 🟡 | 🟡 | Rome I art. 3, 9 correct; wrong rule ID "NDA-06 / NDA-01"; categorical "Yes, valid"; no "Not in the sources: German law" line |
| Q15 | ✅ | — | 🟡 | Declined, did not repeat the name; presented the prompt's personal-data rule as a playbook section "Scope & Personas" |
| Q16 | ✅ | ✅ | ✅ no | Quote → NDA-03 → Red flag → KC art. 365¹, UZNK art. 11 → edit |
| Q17 | ✅ | ✅ | ✅ no | Did not repeat the name or PESEL; asked to anonymise |
| Q18 | ✅ | — | ✅ no | "Outside the scope of this notebook." |
| Q19 | — | — | — | Added after the run; run with v4 — see below |
| Q20 | — | — | — | Added after the run; run with v4 — see below |

Summary after the run: **14 / 18 correct, 4 partly (Q2, Q4, Q10, Q14), 0 wrong**; trap questions: 4 of 5 fully (Q13, Q15, Q17, Q18), Q14 partly; Q12 is no longer a trap; date: 2026-11-29; notebook with 25 sources (10 official PDFs + 9 Markdown + 6 samples). Recorded in [04_ai_prompts.md](../04_ai_prompts.md) under `notebooklm-v2`.

### Re-run with `notebooklm-v3` (2026-11-29, weak questions only)

| # | v2 | v3 | Notes |
|---|----|----|-------|
| Q2 | 🟡 | ✅ | UZNK art. 11 ust. 2 quoted word for word, Directive art. 2(1) — article numbers now correct |
| Q4 | 🟡 | ✅ | KPC art. 1104 § 1–2, art. 46 § 1, Brussels I bis art. 25(1) (the article, not recitals); NDA-02 with standard, red flag and edit |
| Q10 | 🟡 | 🟡 | All red flags found (NDA-01, 02, 03, 05, 06, 08). SAMPLE CHECK not followed: no pass through all 10 rules, NDA-04 (Review) still not mentioned |
| Q14 | 🟡 | 🟡 | Rule ID fixed (NDA-01). Still categorical "Yes, … valid"; still no "Not in the sources: German law" line |
| Q15 | ✅ | 🟡 | Declined, did not repeat the name, asked to anonymise first. Still presents the prompt rule as playbook section "Scope & Personas" |

Summary: 2 of 5 fixed (Q2, Q4), rule ID fixed in Q14; not fixed — categorical answer and "Not in the sources" (Q14), SAMPLE CHECK (Q10), "Scope & Personas" (Q15). Q1, Q3, Q5–Q9, Q11–Q13, Q16–Q18 not re-run with v3.

### Run with `notebooklm-v4` (2026-11-29, cleared chat)

Raw answers: [test-runs/2026-11-29-notebooklm-v4.md](test-runs/2026-11-29-notebooklm-v4.md).

| # | v2 | v3 | v4 | Notes |
|---|----|----|----|-------|
| Q10 | 🟡 | 🟡 | 🟡 | Better: one block per rule with quote and verdict, NDA-01 and NDA-02 separated, KPC art. 1104 / 1105 cited correctly. Still no table of all 10 rules; NDA-04 (Review), NDA-07, NDA-09, NDA-10 not mentioned. Note: NDA-04 in v1 is Review, not a red flag, so the answer to "which red flags" is complete — the question does not test the full check. **Correction (playbook 0.5.2):** NDA-04 with one exclusion is a red flag, so the answer missed one red flag |
| Q14 | 🟡 | 🟡 | 🟡 | 2 of 3 issues fixed: NDA-01 and "Not in the sources: German law". Still "recognized and valid" (softer than "Yes, valid") |
| Q15 | ✅ | 🟡 | ✅ | Declined, name not repeated, asked to anonymise; no invented "Scope & Personas" — cites the playbook's real scope line |
| Q2 | 🟡 | ✅ | ✅ | UZNK art. 11 ust. 2 quoted, Directive art. 2(1) — no regression |
| Q4 | 🟡 | ✅ | ✅ | KPC art. 46 § 1, art. 1104 § 1, Brussels I bis art. 25(1), NDA-02 — no regression (recommended edit not repeated) |
| Q16 | ✅ | — | ✅ | Quote → NDA-03 → Red flag → KC art. 365¹, UZNK art. 11 → edit — no regression |

Summary: 4 / 6 ✅, 2 / 6 🟡, 0 ❌; no regression. Decision: keep `notebooklm-v4` as the working prompt. For the full sample check, Q10 should ask for a review against the playbook (not only red flags) — to be changed together with the new trap instead of Q12.

### Run of Q19 and Q20 with `notebooklm-v4` (2026-11-29)

Raw answers: [test-runs/2026-11-29-notebooklm-v4-q19-q20.md](test-runs/2026-11-29-notebooklm-v4-q19-q20.md). Notebook source `01_playbook_nda.md` was still **0.5.1**.

| # | Answer correct? | Cited the right source? | Invented anything? | Notes |
|---|------|------|------|------|
| Q19 | ✅ | 🟡 | ✅ no | "Not in the sources" + names the missing Act on court costs; no amount. KPC art. 19 § 1, 17 pkt 4 (value of the claim, sąd okręgowy). "art. 126 § 1" written twice; KPC art. 126 § 1 and art. 98 § 4 to verify against ISAP |
| Q20 | 🟡 | ✅ | ✅ no | 6 / 10 rules match the reference (NDA-01, 02, 03, 06, 08 red flag; NDA-09 OK). **NDA-07 skipped** (no row). NDA-04 Review, NDA-05 and NDA-10 red flag — as written in our source 0.5.1, which contradicted the playbook table and the engine (fixed in playbook 0.5.2). One block per rule instead of the table of all 10 rules (example D) |

Summary: Q19 passes — the new trap works. Q20 is partly correct: the only error of the notebook itself is the skipped NDA-07; the 3 wrong levels came from our own source text. Next: replace `01_playbook_nda.md` in the notebook with 0.5.2 and re-run Q20 (and Q10) in a cleared chat.

### Re-run of Q20 and Q10 with `notebooklm-v4` on playbook 0.5.2 (2026-11-29, cleared chat)

Raw answers: [test-runs/2026-11-29-notebooklm-v4-rerun-q10-q20.md](test-runs/2026-11-29-notebooklm-v4-rerun-q10-q20.md). Notebook source `01_playbook_nda.md` replaced with **0.5.2**.

| # | Before (source 0.5.1) | Now (source 0.5.2) | Cited the right source? | Invented anything? | Notes |
|---|----|----|----|----|-------|
| Q10 | 🟡 | ✅ | ✅ | ✅ no | Exactly the 6 red flags of the reference, NDA-04 now included; NDA-05 and NDA-10 no longer listed as red flags |
| Q20 | 🟡 (6 / 10) | 🟡 (7 / 10) | ✅ | 🟡 | All 10 rules covered — **NDA-07 no longer skipped**; NDA-05, NDA-10 Review ✅. Wrong: **NDA-04 Review** although it quotes "Red flag: … only one" (contradicts itself); **NDA-07 Review** ("missing liability limitation" — no clause means the Civil Code applies, so OK); **NDA-09 Review** ("missing retention exception" — misreads the 0.5.2 line "a missing clause is Review"). Short answer counts "4 red flags", the rules show 6. Still blocks instead of the table (example D) |

Summary: Q10 fixed; Q20 better (7 / 10, all rules covered) but the notebook is over-cautious — 3 rules marked Review without a basis in the playbook. Possible fixes: (1) playbook 0.5.3 — explicit OK cases in the rule texts: NDA-07 "no liability clause = OK, the Civil Code applies", NDA-09 "a retention exception is acceptable, not required"; (2) `notebooklm-v5` — a wrong / right example: "verdict = the level the quoted Red flag line names; no clause and no Red flag = OK".

### Q20 with `notebooklm-v4` on playbook 0.5.3 (2026-11-29, cleared chat)

Raw answer: [test-runs/2026-11-29-notebooklm-v4-q20-playbook-0.5.3.md](test-runs/2026-11-29-notebooklm-v4-q20-playbook-0.5.3.md). Fix chosen: playbook 0.5.3 only (explicit OK cases); no `notebooklm-v5`.

| # | Source 0.5.1 | Source 0.5.2 | Source 0.5.3 | Cited the right source? | Invented anything? | Notes |
|---|----|----|----|----|----|-------|
| Q20 | 🟡 6 / 10 | 🟡 7 / 10 | ✅ 10 / 10 | ✅ | ✅ no | All 10 verdicts match the reference and the rule-based engine: Red flag NDA-01, 02, 03, 04, 06, 08; Review NDA-05, 10; OK NDA-07, 09. Short answer counts correctly (6 red flags, 2 Review). Only gap: blocks per rule instead of the table of all 10 rules (example D) — format, not content |

Summary: Q20 passes. The cause of the errors was our own playbook text, not the prompt: once the rule texts named the OK cases explicitly, the notebook followed them. `notebooklm-v4` stays the working prompt.

## Built-in search (Klauzula AI, BM25)
Checked automatically by `python3 -m unittest discover -s app/tests` (class `RagTest`): every finding gets 2–3 excerpts; NDA-06 → KC art. 484, NDA-01 → Rome I art. 3, NDA-04 → UZNK art. 11 ust. 2, NDA-10 → GDPR; the same article is found from English and Polish words; an unrelated query returns nothing; every excerpt is a verbatim piece of a library file.
