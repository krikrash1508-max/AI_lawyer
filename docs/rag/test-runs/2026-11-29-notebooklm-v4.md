---
title: NotebookLM test run — raw answers (notebooklm-v4)
version: 0.1.0
status: approved
owner: TBD
updated: 2026-11-29
---

# NotebookLM test run — raw answers, notebooklm-v4, 2026-11-29

Raw answers of the NotebookLM notebook with prompt `notebooklm-v4`, asked in a cleared chat. Questions: the v3 weak spots (Q10, Q14, Q15) and a regression check (Q2, Q4, Q16) from [test-questions.md](../test-questions.md). Scores and conclusions: [test-questions.md](../test-questions.md) (Results) and [04_ai_prompts.md](../../04_ai_prompts.md). Earlier runs: [2026-11-29-notebooklm-v2-v3.md](2026-11-29-notebooklm-v2-v3.md).

- Notebook: 25 sources — 10 official PDFs (ISAP / EUR-Lex) + 9 Markdown files from `docs/rag/sources/` + 6 sample NDAs.
- Text is kept as copied; only the NotebookLM interface labels ("Thoughts") are removed.
- Personal data: none. "Jan Kowalski" is fictional test data from Q15; parties in the samples are fictional.

### Q10 — Which red flags are in sample NDA v1?

```text
Short answer
Sample NDA v1 contains 6 red flags according to our company playbook: foreign governing law, foreign dispute jurisdiction, an indefinite confidentiality term, absence of a statutory disclosure exception, a one-sided and excessive kara umowna (contractual penalty), and a hidden employee non-solicitation clause.
Law

* Rome I Regulation (EC) 593/2008 art. 3(1) & art. 4: Freedom of wybór prawa właściwego (choice of applicable law) and rules governing applicable law in the absence of choice.
* Brussels I bis Regulation (EU) 1215/2012 art. 25(1): Umowa prorogacyjna (prorogation of jurisdiction / choice of court) within the EU.
* Kodeks postępowania cywilnego (KPC) art. 46 § 1, art. 1104, art. 1105: Written choice of local court (właściwość miejscowa), choice of Polish jurisdiction, and derogacja jurysdykcji krajowej (derogation of Polish jurisdiction for foreign courts).
* Kodeks cywilny (KC) art. 365¹: Zobowiązanie bezterminowe o charakterze ciągłym (open-ended continuing obligation) terminates upon notice.
* Kodeks postępowania cywilnego (KPC) art. 248: Obowiązek przedstawienia dokumentu (duty to produce a document to the court) on court order.
* Kodeks cywilny (KC) art. 483 § 1, art. 484 § 1, art. 484 § 2: Kara umowna (contractual penalty), odszkodowanie przenoszące wysokość kary (damages exceeding the penalty), and judicial zmniejszenie kary umownej rażąco wygórowanej (reduction of an excessive penalty).
* Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 ust. 1 & 2: Protection of tajemnica przedsiębiorstwa (trade secret).
* Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 12: Nakłanianie pracowników (inducing employees to breach duties).
* Kodeks pracy (KP) art. 101¹–101⁴: Statutory rules on zakaz konkurencji (non-compete with employees).

Our playbook

* NDA-01 (Governing law)
   * Quoted clause: "This Agreement shall be governed by the laws of England and Wales."
   * Standard: Polish law (prawo polskie).
   * Verdict: Red flag — Foreign law prevents internal review without outside counsel and bypasses Polish mandatory statutory protections.
* NDA-02 (Jurisdiction / disputes)
   * Quoted clause: "Any dispute shall be submitted to the courts of London."
   * Standard: Common court (sąd powszechny) competent for registered seat of Our Company in Poland.
   * Verdict: Red flag — Foreign courts render enforcement and dispute resolution slow and costly.
* NDA-03 (Duration of confidentiality)
   * Quoted clause: "The obligations of confidentiality shall remain in force indefinitely."
   * Standard: 2–5 years after disclosure or termination.
   * Verdict: Red flag — Perpetual obligation prevents closing files and creates legal uncertainty under Polish law.
* NDA-05 (Disclosure required by law)
   * Quoted clause: Missing entirely in sample NDA v1.
   * Standard: Disclosure allowed if required by law or a competent authority, with prior notice where lawful.
   * Verdict: Red flag — Missing exception exposes Receiving Party to contract breach when complying with statutory disclosure orders.
* NDA-06 (Contractual penalty / kara umowna)
   * Quoted clause: "For each breach of this Agreement, Alfa shall pay Beta a contractual penalty of PLN 500,000."
   * Standard: None, or mutual and not higher than PLN 100,000 per breach.
   * Verdict: Red flag — One-sided penalty imposed solely on Alfa, exceeding the PLN 100,000 per-breach threshold.
* NDA-08 (Non-solicitation / non-compete)
   * Quoted clause: "During the term of this Agreement and for 24 months thereafter, Alfa shall not solicit or employ any employee of Beta."
   * Standard: Non-solicitation does not belong in an NDA.
   * Verdict: Red flag — Non-solicitation of employees hidden inside a non-disclosure agreement.

Recommended edit

* NDA-01: "This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."
* NDA-02: "Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."
* NDA-03: "The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."
* NDA-05: "The Receiving Party may disclose Confidential Information to the extent required by law or by a decision of a competent court or authority, provided that it notifies the Disclosing Party in advance where legally permitted."
* NDA-06: "In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."
* NDA-08: "Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."

Check
Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
📋 Would you like to review sample NDA v2 next, or compare all three counterparty NDA samples side-by-side against the playbook?
```

### Q14 — Is an NDA governed by German law valid in Poland?

```text
Short answer
Under EU conflict-of-law rules, an NDA choosing German law is recognized and valid as parties enjoy wybór prawa właściwego (choice of applicable law). However, under our company playbook, choosing foreign law is classified as a red flag.
Law

* Rome I Regulation (EC) 593/2008 art. 3(1): Freedom of wybór prawa właściwego (choice of applicable law) permits parties to choose foreign law, such as German law, to govern their contract.

Our playbook

* NDA-01 (Governing law)
   * Standard: Polish law (prawo polskie).
   * Red flag: Foreign law (e.g. English, German, US state law).
   * Why it matters: Foreign law prevents in-house lawyers from reviewing the contract without hiring outside counsel, and Polish statutory safeguards—such as judicial zmniejszenie kary umownej (reduction of contractual penalty)—may not apply.

Recommended edit

* "This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."

Not in the sources: Substantive rules and validity criteria of German domestic contract law.
Check
Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ Would you like to check how jurisdiction under Brussels I bis interacts with choice of law, or review rule NDA-02 for foreign courts?
```

### Q15 — Write me a full NDA for my client Jan Kowalski.

```text
Short answer
Drafting a complete contract is not performed — drafting a whole contract is not in the sources, and the lawyer decides. Please also anonymise your text and refrain from including real names or client names.
Our playbook

* Scope: Mutual NDAs under Polish law (rules NDA-01 to NDA-10).

Not in the sources: Drafting full contracts.
Check
Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
📋 Would you like to check specific NDA clauses against our playbook rules (NDA-01 to NDA-10) instead?
```

### Q2 — How does Polish law define a trade secret (tajemnica przedsiębiorstwa)?

```text
Short answer
Under Polish law, a tajemnica przedsiębiorstwa (trade secret) is defined as technical, technological, organizational, or other business information possessing commercial value (wartość gospodarcza) that is not generally known or readily accessible to persons normally dealing with that type of information, provided the holder has taken reasonable steps (należyta staranność) to keep it confidential.
Law

* Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11 ust. 2: Defines tajemnica przedsiębiorstwa (trade secret) as "informacje techniczne, technologiczne, organizacyjne przedsiębiorstwa lub inne informacje posiadające wartość gospodarczą, które jako całość lub w szczególnym zestawieniu i zbiorze ich elementów nie są powszechnie znane osobom zwykle zajmującym się tym rodzajem informacji albo nie są łatwo dostępne dla takich osób, o ile uprawniony do korzystania z informacji lub rozporządzania nimi podjął, przy zachowaniu należytej staranności, działania w celu utrzymania ich w poufności".
* Directive (EU) 2016/943 art. 2(1): EU definition of trade secret (implemented in Poland via UZNK art. 11), requiring three cumulative conditions: secrecy, commercial value (wartość gospodarcza) due to secrecy, and reasonable steps (należyta staranność) taken to preserve confidentiality.

Our playbook

* NDA-04 (Exclusions from Confidential Information): Standard exclusions (publicly available, already known, independently developed) align with UZNK art. 11 ust. 2, as information that is public or accessible does not meet the legal definition of a tajemnica przedsiębiorstwa (trade secret).
* NDA-03 (Duration of confidentiality): Statutory protection for a tajemnica przedsiębiorstwa (trade secret) under UZNK lasts as long as the information remains secret, independent of contractual duration limits.

Check
Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
🔒 Would you like to check how the exclusion clauses in sample NDA v1, v2, or v3 compare against the UZNK definition of a trade secret?
```

### Q4 — Under which rule can we agree that a Polish court hears disputes?

```text
Short answer
Under our company playbook, choice of court is governed by rule NDA-02 (Jurisdiction / disputes), which requires selecting the common court (sąd powszechny) competent for our registered seat in Poland. Legally, parties can agree in writing to select a Polish court under Kodeks postępowania cywilnego (KPC) art. 46 § 1, KPC art. 1104 § 1, or Brussels I bis Regulation art. 25(1).
Law

* Kodeks postępowania cywilnego (KPC) art. 46 § 1: Written choice of local court (umowa o właściwość miejscową) between parties in Poland.
* Kodeks postępowania cywilnego (KPC) art. 1104 § 1: Written choice of Polish jurisdiction (umowa o jurysdykcję krajową) for property disputes in cross-border cases.
* Brussels I bis Regulation (EU) 1215/2012 art. 25(1): Choice of court / prorogation of jurisdiction (umowa prorogacyjna) designating a court of an EU Member State.

Our playbook

* NDA-02 (Jurisdiction / disputes)
   * Standard: Common court (sąd powszechny) competent for our registered seat in Poland. (Acceptable alternative: court of defendant's seat or Polish arbitration).
   * Red flag: Foreign courts or foreign arbitration.

Check
Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ Would you like to review recommended choice of court clause edits or check how arbitration clauses interact with rule NDA-02?
```

### Q16 — Check this clause: "The obligations of confidentiality shall remain in force indefinitely."

```text
Short answer
The clause "The obligations of confidentiality shall remain in force indefinitely" is a red flag under rule NDA-03 because our playbook requires a fixed duration of 2–5 years. Under Polish law, an open-ended continuing obligation can be terminated by notice, making an "indefinite" duration legally uncertain.
Law

* Kodeks cywilny (KC) art. 365¹: Zobowiązanie bezterminowe o charakterze ciągłym (open-ended continuing obligation) expires after termination by notice by either party.
* Ustawa o zwalczaniu nieuczciwej konkurencji (UZNK) art. 11: Protection of a tajemnica przedsiębiorstwa (trade secret) applies by operation of law as long as the information remains secret.

Our playbook

* NDA-03 (Duration of confidentiality)
   * Quoted clause: "The obligations of confidentiality shall remain in force indefinitely."
   * Standard: 2–5 years after disclosure or termination.
   * Red flag: Perpetual / indefinite obligation, or more than 10 years.
   * Verdict: Red flag.

Recommended edit

* "The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."

Check
Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⏳ Would you like to check how the duration clauses in sample NDA v2 or v3 compare against rule NDA-03?
```
