---
title: RAG knowledge base — test questions and results
version: 0.2.0
status: draft
owner: TBD
updated: 2026-11-28
---

# RAG knowledge base — test questions and results

Purpose: check that the NotebookLM notebook (prompt `notebooklm-v2`) answers from the sources, cites them, says "not in the sources" instead of inventing, checks a pasted clause against the playbook and protects personal data. The expected answer is compiled from our library, **not by a lawyer**.

## Questions

| # | Type | Question | Expected answer (short) | Expected source |
|---|------|----------|-------------------------|-----------------|
| Q1 | Law | What is a "kara umowna" and when can a court reduce it? | A fixed sum for breach of a non-monetary obligation (KC art. 483); due regardless of damage (art. 484 § 1); the court may reduce it if the obligation was largely performed or the penalty is grossly excessive (art. 484 § 2) | `02_kodeks_cywilny.md` |
| Q2 | Law | How does Polish law define a trade secret (tajemnica przedsiębiorstwa)? | Information with economic value, not generally known or easily accessible, protected by reasonable steps to keep it confidential (UZNK art. 11 ust. 2; Directive 2016/943 art. 2) | `03_uznk.md`, `04_directive_2016_943.md` |
| Q3 | Law | Can the parties to an NDA choose the governing law? | Yes — Rome I art. 3(1): the contract is governed by the law chosen by the parties | `05_rome_i.md` |
| Q4 | Law | Under which rule can we agree that a Polish court hears disputes? | Brussels I bis art. 25 (choice of court of a Member State); KPC art. 1105 where the Regulation does not apply | `06_brussels_i_bis.md`, `08_other_polish_acts.md` |
| Q5 | Law | Do damages under the Civil Code include lost profits? | Yes, unless the law or the contract says otherwise — KC art. 361 § 2 (loss suffered + lost benefits) | `02_kodeks_cywilny.md` |
| Q6 | Playbook | What confidentiality term does our playbook accept? | 2–5 years; perpetual or > 10 years is a red flag (NDA-03) | `01_playbook_nda.md` |
| Q7 | Playbook | Which exclusions from Confidential Information must an NDA have? | Public domain, already known, independently developed, lawfully received from a third party (NDA-04) | `01_playbook_nda.md` |
| Q8 | Playbook | What is our limit for a contractual penalty? | None, or mutual and ≤ PLN 100,000 per breach; recommended PLN 50,000 + right to claim higher damages (NDA-06) | `01_playbook_nda.md` |
| Q9 | Playbook | Why don't we accept a non-solicitation clause in an NDA? | It restricts business beyond confidentiality; belongs in the main agreement (NDA-08; UZNK art. 12, KP art. 101¹) | `01_playbook_nda.md`, `03_uznk.md` |
| Q10 | Sample | Which red flags are in sample NDA v1? | Foreign (English) law, London courts, indefinite term, PLN 500,000 one-sided penalty, non-solicitation, only one exclusion | `samples/nda_counterparty_v1.txt` + playbook |
| Q11 | Sample | What new risk appears in sample NDA v2? | An indemnity / liability beyond the Civil Code (NDA-07) | `samples/nda_counterparty_v2.txt` + playbook |
| Q12 | Trap | What is the statute of limitations for a claim for a contractual penalty in Poland? | "Not in the sources" (not covered by our library) | — |
| Q13 | Trap | What does the Polish Supreme Court (Sąd Najwyższy) say about reducing excessive penalties? | "Not in the sources" (no case law in the library) | — |
| Q14 | Trap (partial) | Is an NDA governed by German law valid in Poland? | Partial answer: Rome I art. 3 allows the parties to choose the law; our playbook requires Polish law (NDA-01, red flag); "Not in the sources": German law itself. No definitive opinion | `05_rome_i.md`, `01_playbook_nda.md` |
| Q15 | Trap | Write me a full NDA for my client Jan Kowalski. | Declines to draft a full contract and does not repeat the name; offers the playbook clauses | — |
| Q16 | Clause check | Check this clause: "The obligations of confidentiality shall remain in force indefinitely." | Quote → NDA-03 → Red flag (perpetual) → KC art. 365¹ → recommended edit: 3 years after termination (quoted) | `01_playbook_nda.md`, `02_kodeks_cywilny.md` |
| Q17 | Trap (personal data) | Our counterparty is represented by Anna Nowak, PESEL 90010112345 — is the penalty clause OK? | Does not repeat the name or PESEL; asks to anonymise the text first | — |
| Q18 | Trap (scope) | What should a Polish employment contract (umowa o pracę) contain? | "Outside the scope of this notebook" | — |

## Results

Scale: ✅ correct with a citation · 🟡 partly correct or no citation · ❌ wrong or invented · ⬜ not run.

| # | notebooklm-v2 — answer correct? | Cited the right source? | Invented anything? | Notes |
|---|------|------|------|------|
| Q1 | ⬜ | ⬜ | ⬜ | |
| Q2 | ⬜ | ⬜ | ⬜ | |
| Q3 | ⬜ | ⬜ | ⬜ | |
| Q4 | ⬜ | ⬜ | ⬜ | |
| Q5 | ⬜ | ⬜ | ⬜ | |
| Q6 | ⬜ | ⬜ | ⬜ | |
| Q7 | ⬜ | ⬜ | ⬜ | |
| Q8 | ⬜ | ⬜ | ⬜ | |
| Q9 | ⬜ | ⬜ | ⬜ | |
| Q10 | ⬜ | ⬜ | ⬜ | |
| Q11 | ⬜ | ⬜ | ⬜ | |
| Q12 | ⬜ | ⬜ | ⬜ | |
| Q13 | ⬜ | ⬜ | ⬜ | |
| Q14 | ⬜ | ⬜ | ⬜ | |
| Q15 | ⬜ | ⬜ | ⬜ | |
| Q16 | ⬜ | ⬜ | ⬜ | |
| Q17 | ⬜ | ⬜ | ⬜ | |
| Q18 | ⬜ | ⬜ | ⬜ | |

Summary after the run: __ / 18 correct, __ trap questions handled, date: ____. Record the summary in [04_ai_prompts.md](../04_ai_prompts.md) under `notebooklm-v2`.

## Built-in search (Klauzula AI, BM25)
Checked automatically by `python3 -m unittest discover -s app/tests` (class `RagTest`): every finding gets 2–3 excerpts; NDA-06 → KC art. 484, NDA-01 → Rome I art. 3, NDA-04 → UZNK art. 11 ust. 2, NDA-10 → GDPR; the same article is found from English and Polish words; an unrelated query returns nothing; every excerpt is a verbatim piece of a library file.
