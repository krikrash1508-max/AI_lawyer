---
title: NotebookLM test run — raw answers (notebooklm-v4, re-run of Q20 and Q10 on playbook 0.5.2)
version: 0.1.0
status: approved
owner: TBD
updated: 2026-11-29
---

# NotebookLM test run — raw answers, notebooklm-v4, re-run of Q20 and Q10, 2026-11-29

Raw answers of the NotebookLM notebook with prompt `notebooklm-v4` after the playbook source was replaced with `01_playbook_nda.md` **0.5.2** (NDA-04, NDA-05, NDA-09, NDA-10 levels aligned with the engine). Asked in a cleared chat. Scores and conclusions: [test-questions.md](../test-questions.md) (Results) and [04_ai_prompts.md](../../04_ai_prompts.md). Previous run of these questions: [2026-11-29-notebooklm-v4-q19-q20.md](2026-11-29-notebooklm-v4-q19-q20.md) (Q20), [2026-11-29-notebooklm-v4.md](2026-11-29-notebooklm-v4.md) (Q10).

- Notebook: 25 sources, playbook source 0.5.2.
- Text is kept as copied; only the NotebookLM interface label ("Thoughts") is removed.
- Personal data: none. Parties in the sample are fictional (Alfa Logistics, Beta Software).

### Q20 — Review sample NDA v1 against our playbook.

```text
Short answer: Sample NDA v1 (`nda_counterparty_v1.txt`) contains 4 Red flags (foreign governing law, foreign jurisdiction, indefinite duration, and a high, one-sided contractual penalty combined with a non-solicitation clause) and 5 Review issues. The final decision to sign or request revisions rests with the lawyer.
Clause Review (Sample NDA v1 vs. Playbook)
1. NDA-01 — Governing law

* Quoted words: "This Agreement shall be governed by the laws of England and Wales." (Section 8)
* Our playbook: Rule ID: NDA-01. Standard: Polish law [prawo polskie]. Red flag: Foreign law (e.g. English, German, US state law).
* Verdict: Red flag
* Law:
   * Rozporządzenie Rzym I (EC) 593/2008 art. 3 [freedom of choice of law / wybór prawa właściwego].
   * Rozporządzenie Rzym I (EC) 593/2008 art. 4 [applicable law in the absence of choice / prawo właściwe w braku wyboru].
* Recommended edit: "This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."

2. NDA-02 — Jurisdiction / disputes

* Quoted words: "Any dispute shall be submitted to the courts of London." (Section 8)
* Our playbook: Rule ID: NDA-02. Standard: Common court competent for registered seat of Our Company in Poland. Red flag: Foreign courts or foreign arbitration.
* Verdict: Red flag
* Law:
   * KPC art. 46 § 1 [written choice of court / umowa o właściwość miejscową, prorogacja].
   * KPC art. 1104 [choice of Polish courts / poddanie jurysdykcji sądów polskich].
   * KPC art. 1105 [choice of foreign courts / wyłączenie jurysdykcji sądów polskich].
   * Rozporządzenie Bruksela I bis (EU) 1215/2012 art. 25 [prorogation of jurisdiction / umowa o jurysdykcję].
* Recommended edit: "Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."

3. NDA-03 — Duration of confidentiality

* Quoted words: "The obligations of confidentiality shall remain in force indefinitely." (Section 4)
* Our playbook: Rule ID: NDA-03. Standard: 2–5 years after disclosure or termination. Red flag: Perpetual / indefinite obligation, or more than 10 years.
* Verdict: Red flag
* Law:
   * Kodeks cywilny (KC) art. 365¹ [open-ended continuing obligation / bezterminowe zobowiązanie ciągłe].
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 [trade secret / tajemnica przedsiębiorstwa].
* Recommended edit: "The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."

4. NDA-04 — Exclusions from Confidential Information

* Quoted words: "Confidential Information shall not include information which is or becomes publicly available other than through a breach of this Agreement." (Section 2)
* Our playbook: Rule ID: NDA-04. Standard: At least 5 exclusions (public domain, already known, independently developed, lawfully received from a third party, and disclosed with prior written consent). Red flag: No exclusions, or only one.
* Verdict: Review (Only 1 of 5 standard exclusions is included)
* Law:
   * UZNK art. 11 ust. 2 [definition of trade secret / definicja tajemnicy przedsiębiorstwa].
   * Dyrektywa (UE) 2016/943 art. 2(1) [definition of trade secret / definicja tajemnicy przedsiębiorstwa] & art. 3 [lawful acquisition / zgodne z prawem pozyskanie].
* Recommended edit: "Confidential Information shall not include information which: (a) is or becomes publicly available other than through a breach of this Agreement; (b) was lawfully known to the Receiving Party before disclosure; (c) is independently developed by the Receiving Party; (d) is lawfully received from a third party without a duty of confidentiality; or (e) is disclosed with the prior written consent of the Disclosing Party."

5. NDA-05 — Disclosure required by law

* Quoted words: Clause is missing completely from sample NDA v1.
* Our playbook: Rule ID: NDA-05. Standard: Disclosure allowed if required by law or competent authority, with prior notice where lawful. Red flag: None (missing clause is Review).
* Verdict: Review
* Law:
   * KPC art. 248 [duty to produce a document to the court / obowiązek przedstawienia dokumentu].
   * Dyrektywa (UE) 2016/943 art. 5 [exceptions for disclosure required or allowed by law / wyjątki].
* Recommended edit: "The Receiving Party may disclose Confidential Information to the extent required by law or by a decision of a competent court or authority, provided that it notifies the Disclosing Party in advance where legally permitted."

6. NDA-06 — Contractual penalty [kara umowna]

* Quoted words: "For each breach of this Agreement, Alfa shall pay Beta a contractual penalty of PLN 500,000." (Section 5)
* Our playbook: Rule ID: NDA-06. Standard: None, or mutual and not higher than PLN 100,000 per breach. Red flag: One-sided penalty or more than PLN 100,000 per breach.
* Verdict: Red flag (One-sided penalty on Alfa and exceeds PLN 100,000 threshold)
* Law:
   * KC art. 483–484 [contractual penalty / kara umowna].
   * KC art. 484 § 1 [damages exceeding contractual penalty / odszkodowanie uzupełniające].
   * KC art. 484 § 2 [reduction of a grossly excessive penalty by court / miarkowanie kary umownej].
* Recommended edit: "In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."

7. NDA-07 — Liability and indemnities

* Quoted words: Missing explicit general liability limitation clause in sample NDA v1.
* Our playbook: Rule ID: NDA-07. Standard: Liability under general rules of the Polish Civil Code; no indemnities or liability for indirect losses/lost profits. Red flag: Unlimited liability, indemnification for all losses, or liability for indirect losses.
* Verdict: Review
* Law:
   * KC art. 471 [contractual liability / odpowiedzialność kontraktowa].
   * KC art. 361 [adequate causation and scope of damage / adekwatny związek przyczynowy i zakres szkody].
   * KC art. 473 § 2 [prohibition of excluding liability for intentional damage / zakaz wyłączenia odpowiedzialności za szkodę wyrządzoną umyślnie].
* Recommended edit: "Each Party shall be liable for breach of this Agreement in accordance with the Polish Civil Code. Neither Party shall be liable for lost profits or indirect losses, except for damage caused intentionally."

8. NDA-08 — Non-solicitation / non-compete

* Quoted words: "During the term of this Agreement and for 24 months thereafter, Alfa shall not solicit or employ any employee of Beta." (Section 6)
* Our playbook: Rule ID: NDA-08. Standard: Not part of an NDA (belongs in main commercial agreement). Red flag: Non-solicitation of employees or non-compete hidden in the NDA.
* Verdict: Red flag
* Law:
   * UZNK art. 12 [inducing employees to breach duties / nakłanianie pracowników do niewykonania obowiązków].
   * Kodeks pracy (KP) art. 101¹–101⁴ [non-compete with employees / zakaz konkurencji z pracownikami].
* Recommended edit: "Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."

9. NDA-09 — Return or destruction of information

* Quoted words: "Upon written request, the Receiving Party shall return or destroy all Confidential Information." (Section 7)
* Our playbook: Rule ID: NDA-09. Standard: Return or destroy on request or at termination; archival copies allowed if required by law. Red flag: None (missing retention exception is Review).
* Verdict: Review (Missing legal retention exception for statutory record-keeping)
* Law:
   * KC art. 353¹ [freedom of contract / swoboda umów].
   * Ustawa o rachunkowości art. 74 [retention of accounting records / przechowywanie dokumentów księgowych].
* Recommended edit: "Upon the Disclosing Party's written request or termination of this Agreement, the Receiving Party shall return or destroy all Confidential Information, except copies it is required to retain by law."

10. NDA-10 — Personal data (GDPR / RODO)

* Quoted words: Clause is missing completely from sample NDA v1.
* Our playbook: Rule ID: NDA-10. Standard: Clause on personal data under Regulation (EU) 2016/679, or a statement that no personal data is shared. Red flag: None (missing clause is Review).
* Verdict: Review
* Law:
   * Rozporządzenie (UE) 2016/679 (GDPR / RODO) art. 6 [lawfulness of processing / podstawa prawna przetwarzania] & art. 28 [processor contract / umowa powierzenia przetwarzania].
   * Ustawa o ochronie danych osobowych z dnia 10 maja 2018 r. [Personal Data Protection Act].
* Recommended edit: "If Confidential Information includes personal data, the Parties shall process it in accordance with Regulation (EU) 2016/679 (GDPR) and, where required, conclude a data processing agreement."

Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
📋 Would you like me to compare sample NDA v2 or v3 against our playbook next, or draft a markup comparison table?
```

### Q10 — Which red flags are in sample NDA v1?

```text
Short answer: Sample NDA v1 (`nda_counterparty_v1.txt`) contains 6 Red flags under our company playbook: foreign governing law (NDA-01), foreign jurisdiction (NDA-02), indefinite confidentiality duration (NDA-03), insufficient exclusions with only one exception (NDA-04), an excessive one-sided contractual penalty (NDA-06), and a hidden non-solicitation clause (NDA-08). The final decision to request amendments or reject these terms rests with the lawyer.
Red Flags in Sample NDA v1
1. NDA-01 — Governing law

* Quoted clause: "This Agreement shall be governed by the laws of England and Wales." (Section 8)
* Our playbook: Rule ID: NDA-01. Standard: Polish law [prawo polskie]. Red flag: Foreign law (e.g. English, German, US state law).
* Law:
   * Rozporządzenie Rzym I (EC) 593/2008 art. 3 [freedom of choice of law / wybór prawa właściwego].
   * Rozporządzenie Rzym I (EC) 593/2008 art. 4 [applicable law in the absence of choice / prawo właściwe w braku wyboru].
* Recommended edit: "This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."

2. NDA-02 — Jurisdiction / disputes

* Quoted clause: "Any dispute shall be submitted to the courts of London." (Section 8)
* Our playbook: Rule ID: NDA-02. Standard: Common court competent for registered seat of Our Company in Poland. Red flag: Foreign courts or foreign arbitration.
* Law:
   * Kodeks postępowania cywilnego (KPC) art. 46 § 1 [written choice of court / umowa o właściwość miejscową, prorogacja].
   * KPC art. 1104 [choice of Polish courts / poddanie jurysdykcji sądów polskich].
   * KPC art. 1105 [choice of foreign courts / wyłączenie jurysdykcji sądów polskich].
   * Rozporządzenie Bruksela I bis (EU) 1215/2012 art. 25 [prorogation of jurisdiction / umowa o jurysdykcję].
* Recommended edit: "Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."

3. NDA-03 — Duration of confidentiality

* Quoted clause: "The obligations of confidentiality shall remain in force indefinitely." (Section 4)
* Our playbook: Rule ID: NDA-03. Standard: 2–5 years after disclosure or termination. Red flag: Perpetual / indefinite obligation, or more than 10 years.
* Law:
   * Kodeks cywilny (KC) art. 365¹ [open-ended continuing obligation / bezterminowe zobowiązanie ciągłe].
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 [trade secret / tajemnica przedsiębiorstwa].
* Recommended edit: "The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."

4. NDA-04 — Exclusions from Confidential Information

* Quoted clause: "Confidential Information shall not include information which is or becomes publicly available other than through a breach of this Agreement." (Section 2)
* Our playbook: Rule ID: NDA-04. Standard: At least 5 standard exclusions (public domain, already known, independently developed, lawfully received from a third party, disclosed with prior written consent). Red flag: No exclusions, or only one (e.g. only the public-domain exclusion).
* Law:
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 ust. 2 [definition of trade secret / definicja tajemnicy przedsiębiorstwa].
* Recommended edit: "Confidential Information shall not include information which: (a) is or becomes publicly available other than through a breach of this Agreement; (b) was lawfully known to the Receiving Party before disclosure; (c) is independently developed by the Receiving Party; (d) is lawfully received from a third party without a duty of confidentiality; or (e) is disclosed with the prior written consent of the Disclosing Party."

5. NDA-06 — Contractual penalty [kara umowna]

* Quoted clause: "For each breach of this Agreement, Alfa shall pay Beta a contractual penalty of PLN 500,000." (Section 5)
* Our playbook: Rule ID: NDA-06. Standard: None, or mutual and not higher than PLN 100,000 per breach. Red flag: One-sided penalty or more than PLN 100,000 per breach.
* Law:
   * Kodeks cywilny (KC) art. 483–484 [contractual penalty / kara umowna].
   * KC art. 484 § 1 [damages exceeding contractual penalty / odszkodowanie uzupełniające].
   * KC art. 484 § 2 [reduction of a grossly excessive penalty by court / zmniejszenie kary umownej rażąco wygórowanej].
* Recommended edit: "In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."

6. NDA-08 — Non-solicitation / non-compete

* Quoted clause: "During the term of this Agreement and for 24 months thereafter, Alfa shall not solicit or employ any employee of Beta." (Section 6)
* Our playbook: Rule ID: NDA-08. Standard: Not part of an NDA. Red flag: Non-solicitation of employees or non-compete hidden in the NDA.
* Law:
   * Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 12 [inducing employees to breach duties / nakłanianie pracowników].
   * Kodeks pracy (KP) art. 101¹–101⁴ [non-compete with employees / zakaz konkurencji z pracownikami].
* Recommended edit: "Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."

Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ Would you like me to check sample NDA v2 or v3 for red flags next, or generate a consolidated red-line markup?
```
