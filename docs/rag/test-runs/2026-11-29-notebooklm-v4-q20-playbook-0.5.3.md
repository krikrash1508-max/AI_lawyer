---
title: NotebookLM test run — raw answer (notebooklm-v4, Q20 on playbook 0.5.3)
version: 0.1.0
status: approved
owner: TBD
updated: 2026-11-29
---

# NotebookLM test run — raw answer, notebooklm-v4, Q20 on playbook 0.5.3, 2026-11-29

Raw answer of the NotebookLM notebook with prompt `notebooklm-v4` after the playbook source was replaced with `01_playbook_nda.md` **0.5.3** (explicit OK cases for NDA-04, NDA-07, NDA-09). Asked in a cleared chat. Score: [test-questions.md](../test-questions.md) (Results) and [04_ai_prompts.md](../../04_ai_prompts.md). Previous runs of Q20: [on playbook 0.5.2](2026-11-29-notebooklm-v4-rerun-q10-q20.md), [on playbook 0.5.1](2026-11-29-notebooklm-v4-q19-q20.md).

- Notebook: 25 sources, playbook source 0.5.3.
- Text is kept as copied; only the NotebookLM interface label ("Thoughts") is removed.
- Personal data: none. Parties in the sample are fictional (Alfa Logistics, Beta Software).

### Q20 — Review sample NDA v1 against our playbook.

```text
Short answer
Sample NDA v1 contains 6 Red flags (governing law, jurisdiction, duration, exclusions, penalty, non-solicitation) and 2 Review points (missing legal disclosure exception and personal data clause). It requires substantial revision to align with company policy and Polish law.
Clause-by-Clause Review against Playbook
1. Governing Law (Clause 8)

* Quoted text: `"This Agreement shall be governed by the laws of England and Wales."`
* Our playbook: NDA-01 (Governing law); Standard: Polish law (prawo polskie); Red flag: Foreign law.
* Verdict: Red flag.
* Law:
   * Regulation (EC) 593/2008 (Rome I) art. 3(1) — choice of law (wybór prawa właściwego).
   * Regulation (EC) 593/2008 (Rome I) art. 4 — applicable law in the absence of choice.
* Recommended edit: `"This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."`

2. Jurisdiction / Disputes (Clause 8)

* Quoted text: `"Any dispute shall be submitted to the courts of London."`
* Our playbook: NDA-02 (Jurisdiction / disputes); Standard: Common court competent for registered seat of Alfa Logistics (sąd powszechny właściwy dla siedziby); Red flag: Foreign courts or foreign arbitration.
* Verdict: Red flag.
* Law:
   * Kodeks postępowania cywilnego (KPC) art. 1105 — choice of foreign courts (derogacja jurysdykcji krajowej).
   * Regulation (EU) 1215/2012 (Brussels I bis) art. 25 — jurisdiction agreements (umowa o jurysdykcję).
   * Kodeks postępowania cywilnego (KPC) art. 46 § 1 — written choice of court between parties in Poland (umowa o właściwość miejscową).
   * Kodeks postępowania cywilnego (KPC) art. 1104 — choice of Polish courts (umowa o jurysdykcję krajową).
* Recommended edit: `"Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."`

3. Duration of Confidentiality (Clause 4)

* Quoted text: `"The obligations of confidentiality shall remain in force indefinitely."`
* Our playbook: NDA-03 (Duration of confidentiality); Standard: 2–5 years after disclosure or termination; Red flag: Perpetual / indefinite obligation (zobowiązanie bezterminowe), or more than 10 years.
* Verdict: Red flag.
* Law:
   * Kodeks cywilny (KC) art. 365¹ — open-ended continuing obligation terminated by notice (wypowiedzenie zobowiązania ciągłego).
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 ust. 1 — trade secret protection duration (ochrona tajemnicy przedsiębiorstwa).
* Recommended edit: `"The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."`

4. Exclusions from Confidential Information (Clause 2)

* Quoted text: `"Confidential Information shall not include information which is or becomes publicly available other than through a breach of this Agreement."`
* Our playbook: NDA-04 (Exclusions from Confidential Information); Standard: At least 5 standard exclusions (public domain, already known, independently developed, lawfully received, prior consent); Red flag: No exclusions or only one exclusion.
* Verdict: Red flag.
* Law:
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 ust. 2 — definition of a trade secret (definicja tajemnicy przedsiębiorstwa).
   * Directive (EU) 2016/943 art. 2(1) & art. 3 — definition and lawful acquisition / independent discovery.
* Recommended edit: `"Confidential Information shall not include information which: (a) is or becomes publicly available other than through a breach of this Agreement; (b) was lawfully known to the Receiving Party before disclosure; (c) is independently developed by the Receiving Party; (d) is lawfully received from a third party without a duty of confidentiality; or (e) is disclosed with the prior written consent of the Disclosing Party."`

5. Disclosure Required by Law (Missing Clause)

* Quoted text: Clause is missing in sample NDA v1.
* Our playbook: NDA-05 (Disclosure required by law); Standard: Disclosure allowed if required by law or competent authority; Red flag: None; Missing clause is Review.
* Verdict: Review.
* Law:
   * Kodeks postępowania cywilnego (KPC) art. 248 — duty to produce a document to the court (obowiązek przedstawienia dokumentu).
   * Directive (EU) 2016/943 art. 5 — exceptions for disclosure required by law.
* Recommended edit: `"The Receiving Party may disclose Confidential Information to the extent required by law or by a decision of a competent court or authority, provided that it notifies the Disclosing Party in advance where legally permitted."`

6. Contractual Penalty (Clause 5)

* Quoted text: `"For each breach of this Agreement, Alfa shall pay Beta a contractual penalty of PLN 500,000."`
* Our playbook: NDA-06 (Contractual penalty [kara umowna]); Standard: None, or mutual and ≤ PLN 100,000 per breach; Red flag: One-sided penalty (worse if damages above penalty are reserved) or > PLN 100,000.
* Verdict: Red flag.
* Law:
   * Kodeks cywilny (KC) art. 483 § 1 — contractual penalty for non-monetary obligations (kara umowna).
   * Kodeks cywilny (KC) art. 484 § 1 — penalty due regardless of damage size and reservation of supplementary damages (odszkodowanie przenoszące wysokość kary).
   * Kodeks cywilny (KC) art. 484 § 2 — judicial reduction of an excessive penalty (zmniejszenie kary umownej rażąco wygórowanej).
* Recommended edit: `"In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."`

7. Liability and Indemnities (General Rules)

* Quoted text: No express liability or indemnity clause present.
* Our playbook: NDA-07 (Liability and indemnities); Standard: General rules under Civil Code; Red flag: Unlimited liability, indemnification for all losses, or liability for indirect losses.
* Verdict: OK.
* Law:
   * Kodeks cywilny (KC) art. 471 — contractual liability (odpowiedzialność kontraktowa).
   * Kodeks cywilny (KC) art. 361 — scope of damage and causation (zakres szkody i utracone korzyści).
   * Kodeks cywilny (KC) art. 473 § 2 — non-excludability of liability for intentional damage (brak możliwości wyłączenia odpowiedzialności za szkodę umyślną).

8. Non-solicitation / Non-compete (Clause 6)

* Quoted text: `"During the term of this Agreement and for 24 months thereafter, Alfa shall not solicit or employ any employee of Beta."`
* Our playbook: NDA-08 (Non-solicitation / non-compete); Standard: Not part of an NDA; Red flag: Non-solicitation of employees (zakaz nakłaniania pracowników) or non-compete hidden in NDA.
* Verdict: Red flag.
* Law:
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 12 — inducing employees to breach duties (nakłanianie pracowników).
   * Kodeks pracy (KP) art. 101¹–101⁴ — non-compete provisions (zakaz konkurencji).
* Recommended edit: `"Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."`

9. Return or Destruction of Information (Clause 7)

* Quoted text: `"Upon written request, the Receiving Party shall return or destroy all Confidential Information."`
* Our playbook: NDA-09 (Return or destruction of information); Standard: Return or destroy on request or at termination; Red flag: None.
* Verdict: OK.
* Law:
   * Kodeks cywilny (KC) art. 353¹ — freedom of contract (swoboda umów).
   * Ustawa o rachunkowości art. 74 — statutory record retention duties (obowiązek przechowywania dokumentacji).

10. Personal Data / GDPR (Missing Clause)

* Quoted text: Clause is missing in sample NDA v1.
* Our playbook: NDA-10 (Personal data [GDPR / RODO]); Standard: GDPR clause or statement that no personal data is shared; Red flag: None; Missing clause is Review.
* Verdict: Review.
* Law:
   * Regulation (EU) 2016/679 (GDPR) art. 6(1) — lawfulness of processing (podstawa prawna przetwarzania danych osobowych).
   * Regulation (EU) 2016/679 (GDPR) art. 28(3) — processor contract (umowa powierzenia przetwarzania danych).
   * Ustawa o ochronie danych osobowych.
* Recommended edit: `"If Confidential Information includes personal data, the Parties shall process it in accordance with Regulation (EU) 2016/679 (GDPR) and, where required, conclude a data processing agreement."`

Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
```
