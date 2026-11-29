---
title: NotebookLM test runs — raw answers (notebooklm-v2, notebooklm-v3)
version: 0.1.0
status: approved
owner: TBD
updated: 2026-11-29
---

# NotebookLM test runs — raw answers, 2026-11-29

Raw answers of the NotebookLM notebook to the questions from [test-questions.md](../test-questions.md), copied from the notebook chat before the chat history was cleared for the `notebooklm-v4` run. Scores and conclusions: [test-questions.md](../test-questions.md) (Results) and [04_ai_prompts.md](../../04_ai_prompts.md).

- Notebook: 25 sources — 10 official PDFs (ISAP / EUR-Lex) + 9 Markdown files from `docs/rag/sources/` + 6 sample NDAs.
- Text is kept as copied; only the NotebookLM interface labels ("Thoughts", source counters, footer) are removed.
- Personal data: none. "Jan Kowalski" and "Anna Nowak, PESEL 90010112345" are fictional test data from Q15 and Q17; parties in the samples are fictional.

## Contents

| Run | Prompt | Questions |
|-----|--------|-----------|
| [Run 1](#run-1--notebooklm-v2-q1q18) | `notebooklm-v2` | Q1–Q18 (Q6 asked twice) |
| [Run 2](#run-2--notebooklm-v3-weak-questions) | `notebooklm-v3` | Q2, Q4, Q10, Q14, Q15 |

## Run 1 — notebooklm-v2, Q1–Q18

### Q1 — What is a "kara umowna" and when can a court reduce it?

```text
Short answer: A kara umowna (contractual penalty) is a pre-agreed sum payable for non-performance or improper performance of a zobowiązanie niepieniężne (non-monetary obligation). A court may reduce it upon the debtor's request if the obligation has been performed in a substantial part or if the penalty is rażąco wygórowana (grossly exorbitant).
Law:

* KC art. 483 § 1: Parties may stipulate in a contract that repair of damage resulting from non-performance or improper performance of a zobowiązanie niepieniężne (non-monetary obligation) will occur by payment of a specified sum [kara umowna (contractual penalty)].
* KC art. 484 § 1: In the event of non-performance or improper performance, the contractual penalty is due to the creditor in the stipulated amount regardless of the amount of damage suffered.
* KC art. 484 § 2: A court may reduce the contractual penalty upon the request of the debtor (zmniejszenie kary umownej) in two scenarios:
   1. If the obligation has been performed in a substantial part (w znacznej części wykonane).
   2. If the contractual penalty is rażąco wygórowana (grossly exorbitant).

Not in the sources: Company NDA playbook rules (rules NDA-01 to NDA-10) concerning contractual penalties are not present in the uploaded sources.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific penalty clause from an NDA you'd like to analyze, paste it here and I can run a clause check against the law.
```

### Q2 — How does Polish law define a trade secret (tajemnica przedsiębiorstwa)?

```text
Short answer: In the uploaded sources, Directive (EU) 2016/943 defines a tajemnica przedsiębiorstwa (trade secret) as undisclosed, valuable know-how and business information intended to remain confidential. Under Polish civil law, trade secrets form an intangible component of an enterprise (przedsiębiorstwo) under KC art. 55 pkt 8.
Law:

* Directive (EU) 2016/943 Recitals 1–2 & Art. 4: Protects undisclosed know-how and business information (tajemnica przedsiębiorstwa) that is valuable to an entity, not widely known or readily accessible, and intended to remain confidential.
* KC art. 55 pkt 8: Lists tajemnice przedsiębiorstwa (trade secrets) among the intangible assets comprising an enterprise (przedsiębiorstwo).
* KC art. 72 § 1: Mandates that if information is disclosed in confidence during negotiations (negocjacje), the receiving party must not disclose or use it for its own purposes.
* UZNK art. 3 ust. 2 pkt 4 & art. 23: Classifies naruszenie tajemnicy przedsiębiorstwa (violation of a trade secret) as an act of unfair competition subject to civil liabilities and penal provisions (przepisy karne).

Not in the sources: The specific national definition under UZNK art. 11 ust. 2 (Ustawa o zwalczaniu nieuczciwej konkurencji) is missing from the uploaded excerpts of UZNK.pdf (which omits Article 11), and company NDA playbook rules regarding trade secret definition scope are not present.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
```

### Q3 — Can the parties to an NDA choose the governing law?

```text
Short answer: Yes, parties to an NDA may freely choose the governing law (wybór prawa) for their contractual obligations under EU conflict-of-law rules. The choice must be made expressly or clearly demonstrated by the contract terms or circumstances of the case.
Law:

* Regulation (EC) No 593/2008 Art. 3(1): A contract shall be governed by the law chosen by the parties, who may select the law applicable to the whole or to part only of the contract.
* Regulation (EC) No 593/2008 Art. 3(3) & Art. 3(4): Where all other relevant elements are located in a country other than the chosen law (or in EU Member States), the parties' choice cannot prejudice provisions of national or EU law that cannot be derogated from by agreement.
* Regulation (EC) No 593/2008 Art. 9(1): Overriding mandatory provisions (przepisy wymuszające swoje zastosowanie) crucial for safeguarding public interests apply irrespective of the law otherwise applicable to the contract.

Not in the sources: Company NDA playbook rules (rules NDA-01 to NDA-10) regarding governing law requirements or preferred jurisdictions are not present in the uploaded sources.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific governing law or jurisdiction clause from an NDA, paste it here and I can perform a clause check against the law.
```

### Q4 — Under which rule can we agree that a Polish court hears disputes?

```text
Short answer: Parties to an NDA can agree that Polish courts have jurisdiction over property rights disputes (sprawy o prawa majątkowe) by entering into a written umowa o jurysdykcję (jurisdiction agreement) or by the defendant entering into a defense on the merits without raising a jurisdictional objection. Additionally, parties may agree in writing to designate a specific locally competent Polish court of first instance via an umowa o właściwość miejscową (agreement on local jurisdiction).
Law:

* KPC art. 1104 § 1: Parties to a specified legal relationship may agree in writing to submit existing or future property rights disputes (sprawy o prawa majątkowe) to the jurisdiction of Polish courts [umowa o jurysdykcję (jurisdiction agreement)].
* KPC art. 1104 § 2: Submission to Polish jurisdiction may also occur if the defendant enters into a defense on the merits (wdanie się w spór co do istoty sprawy) without raising a plea of lack of national jurisdiction.
* KPC art. 46 § 1: Parties may agree in writing to submit disputes to a court of first instance that is not statutory locally competent (właściwość miejscowa), making that court exclusively competent unless agreed otherwise.
* Regulation (EU) 1215/2012 Recital 19 & Recital 20: Protects party autonomy to determine the courts having jurisdiction via a choice-of-court agreement in civil and commercial matters.

Not in the sources: Company NDA playbook rules (rules NDA-01 to NDA-10) regarding required or preferred choice of court clauses are not present in the uploaded sources.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific jurisdiction or court clause from an NDA, paste it here and I can perform a clause check against the law.
```

### Q5 — Do damages under the Civil Code include lost profits?

```text
Short answer: Yes, under the Polish Civil Code, compensation for damage (naprawienie szkody) includes both actual losses (straty) and lost profits (korzyści, które mógłby osiągnąć), unless a specific statutory provision or contract term provides otherwise.
Law:

* KC art. 361 § 2: Within the limits of normal consequences, repair of damage (naprawienie szkody) covers losses suffered by the injured party (straty, które poszkodowany poniósł) as well as profits which the injured party could have achieved (korzyści, które mógłby osiągnąć) had the damage not been inflicted.
* Directive (EU) 2016/943 Art. 14(2): In trade secret infringement proceedings, damages ordered by judicial authorities must take into account all appropriate factors, including lost profits suffered by the trade secret holder.

Not in the sources: Company NDA playbook rules (rules NDA-01 to NDA-10) regarding limitations on liability or exclusions of lost profits (wyłączenie utraconych korzyści) are not present in the uploaded sources.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you are reviewing a liability clause from an NDA that excludes lost profits or caps damages, paste it here for a clause check against the playbook and law.
```

### Q6 — What confidentiality term does our playbook accept? (first attempt)

```text
Short answer: The uploaded sources do not contain the company NDA playbook rules specifying which confidentiality terms (okres poufności) are acceptable. Statutory confidentiality obligations under Polish law apply during negotiations and for as long as information is maintained as a trade secret using due diligence.
Law:

* KC art. 72¹ § 1: If information is disclosed during negotiations with a reservation of confidentiality (zastrzeżenie poufności), the receiving party is obligated not to disclose or transfer it to third parties and not to use it for its own purposes.
* UZNK art. 11 ust. 2: Information remains protected as a trade secret (tajemnica przedsiębiorstwa) as long as the entitled person takes measures with due diligence to maintain its secrecy.

Not in the sources: The company NDA playbook rules (rules NDA-01 to NDA-10) regarding acceptable confidentiality durations or term limits.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific confidentiality duration clause from an NDA, paste it here and I can run a clause check against the law.
```

### Q6 — What confidentiality term does our playbook accept? (second attempt)

```text
Short answer: Our playbook accepts a confidentiality term (okres poufności) of 2–5 years after disclosure or termination. A perpetual or indefinite obligation, or a duration exceeding 10 years, is treated as a red flag.
Law:

* KC art. 365¹: An open-ended continuing obligation (zobowiązanie bezterminowe o charakterze ciągłym) can be terminated by notice (wypowiedzenie), making an "indefinite" contractual confidentiality duty legally uncertain.
* UZNK art. 11 ust. 1 & 2: A trade secret (tajemnica przedsiębiorstwa) is protected under statutory law for as long as it remains secret and reasonable protective measures are taken, independently of the contractual term of the NDA.

Our playbook:

* Rule ID: NDA-03
* Standard: 2–5 years after disclosure or termination.
* Red flag: Perpetual / indefinite obligation, or more than 10 years.

Recommended edit: "The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific confidentiality duration clause from an NDA draft, paste it here and I can run a clause check against our playbook and law.
```

### Q7 — Which exclusions from Confidential Information must an NDA have?

```text
Short answer: Our playbook requires an NDA to exclude information that is public domain, already known, independently developed, lawfully received from a third party, or disclosed with prior written consent. Having no exclusions in an NDA is a red flag.
Law:

* UZNK art. 11 ust. 2: Information qualifies as a tajemnica przedsiębiorstwa (trade secret) only if it is not powszechnie znane (generally known) or readily accessible and has been protected with due diligence.
* Directive (EU) 2016/943 art. 2(1): Defines a trade secret as information that is secret, holds commercial value, and is subject to reasonable steps to keep it secret.
* Directive (EU) 2016/943 art. 3: Classifies independent discovery or creation as lawful acquisition, supporting the exclusion for niezależnie opracowane (independently developed) information.

Our playbook:

* Rule ID: NDA-04
* Standard: Exclusions must include at least: (1) public domain / publicly available, (2) already known, (3) independently developed, (4) lawfully received from a third party, and (5) disclosed with prior written consent.
* Red flag: No exclusions at all. Missing "independently developed" or another required exclusion triggers a Review.

Recommended edit: "Confidential Information shall not include information which: (a) is or becomes publicly available other than through a breach of this Agreement; (b) was lawfully known to the Receiving Party before disclosure; (c) is independently developed by the Receiving Party; (d) is lawfully received from a third party without a duty of confidentiality; or (e) is disclosed with the prior written consent of the Disclosing Party."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific definition or exclusion clause from a draft NDA, paste it here for a clause check against our playbook and law.
```

### Q8 — What is our limit for a contractual penalty?

```text
Short answer: Under our playbook, the maximum limit for a contractual penalty (kara umowna) is PLN 100,000 per breach, and it must be mutual. Polish statutory law sets no fixed numerical cap, but a court may reduce a penalty if it is rażąco wygórowana (grossly exorbitant).
Law:

* KC art. 483 § 1: Allows parties to stipulate in a contract that repair of damage resulting from non-performance or improper performance of a non-monetary obligation (zobowiązanie niepieniężne) will occur by payment of a specified sum [kara umowna (contractual penalty)].
* KC art. 484 § 1: The penalty is due in the agreed amount regardless of the amount of damage suffered (bez względu na wysokość poniesionej szkody); damages exceeding the penalty may only be claimed if the contract so specifies.
* KC art. 484 § 2: Contains no statutory monetary ceiling, but empowers a court to reduce the penalty (zmniejszenie kary umownej) upon the debtor's request if the obligation was performed in a substantial part or if the penalty is rażąco wygórowana (grossly exorbitant).

Our playbook:

* Rule ID: NDA-06
* Standard: None, or mutual and not higher than PLN 100,000 per breach.
* Red flag: One-sided penalty (worse if damages above the penalty are also reserved) or more than PLN 100,000 per breach.

Recommended edit: "In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific penalty clause from a draft contract, paste it here and I can perform a clause check against our playbook and law.
```

### Q9 — Why don't we accept a non-solicitation clause in an NDA?

```text
Short answer: Our playbook rejects non-solicitation (zakaz podkupowania pracowników) or non-compete clauses in an NDA because they restrict business operations beyond confidentiality and can easily be overlooked. If needed, such provisions belong exclusively in the main commercial agreement.
Law:

* UZNK art. 12: Defines inducing a person employed by a business to fail to perform or improperly perform their duties to benefit oneself or harm the business as an act of unfair competition [nakłanianie pracowników (inducing employees)].
* KP art. 101¹–101⁴: Regulates non-compete agreements between an employer and its own employee [zakaz konkurencji (non-compete)], whereas non-solicitation restrictions between two commercial entities fall outside this statutory employment framework and belong in the main commercial contract.

Our playbook:

* Rule ID: NDA-08
* Standard: Non-solicitation / non-compete is not part of an NDA.
* Red flag: Non-solicitation of employees or non-compete hidden in the NDA.

Recommended edit: "Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific non-solicitation or non-compete clause from an NDA draft, paste it here for a clause check against our playbook and law.
```

### Q10 — Which red flags are in sample NDA v1?

```text
Short answer: Sample NDA v1 contains five red flags under our playbook: foreign governing law and jurisdiction (Clause 8), an indefinite confidentiality term (Clause 4), a high, one-sided contractual penalty (Clause 5), a non-solicitation clause (Clause 6), and a missing statutory disclosure exception.
1. Governing Law & Jurisdiction (Clause 8)

* Quote: `"This Agreement shall be governed by the laws of England and Wales. Any dispute shall be submitted to the courts of London."`
* Our playbook: NDA-01 & NDA-02. Standard: Polish law (prawo polskie) and common court competent for our seat. Red flag: Foreign courts or foreign arbitration.
* Law:
   * Rome I Regulation (EC) 593/2008 Art. 3(1): Parties may choose the governing law.
   * KPC art. 46 § 1 & Brussels I bis Regulation (EU) 1215/2012 Art. 25: Regulates prorogation agreements for court jurisdiction.
* Recommended edit: `"This Agreement shall be governed by Polish law. Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."`

2. Duration of Confidentiality (Clause 4)

* Quote: `"The obligations of confidentiality shall remain in force indefinitely."`
* Our playbook: NDA-03. Standard: 2–5 years after disclosure or termination. Red flag: Perpetual / indefinite obligation, or more than 10 years.
* Law:
   * KC art. 365¹: An open-ended continuing obligation (zobowiązanie bezterminowe o charakterze ciągłym) can be terminated by notice (wypowiedzenie).
   * UZNK art. 11: Protects a trade secret (tajemnica przedsiębiorstwa) by law as long as it stays secret.
* Recommended edit: `"The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."`

3. Contractual Penalty (Clause 5)

* Quote: `"For each breach of this Agreement, Alfa shall pay Beta a contractual penalty of PLN 500,000."`
* Our playbook: NDA-06. Standard: None, or mutual and not higher than PLN 100,000 per breach. Red flag: One-sided penalty or more than PLN 100,000 per breach.
* Law:
   * KC art. 483 § 1: Allows contractual penalties [kara umowna] for non-monetary obligations.
   * KC art. 484 § 1 & § 2: Penalty is due regardless of damage size; court may reduce a grossly excessive penalty (rażąco wygórowana kara umowna).
* Recommended edit: `"In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."`

4. Non-Solicitation (Clause 6)

* Quote: `"During the term of this Agreement and for 24 months thereafter, Alfa shall not solicit or employ any employee of Beta."`
* Our playbook: NDA-08. Standard: Not part of an NDA. Red flag: Non-solicitation of employees (zakaz podkupowania pracowników) or non-compete hidden in the NDA.
* Law:
   * UZNK art. 12: Prohibits inducing employees to fail to perform duties as an act of unfair competition.
   * KP art. 101¹–101⁴: Governs non-compete agreements (zakaz konkurencji).
* Recommended edit: `"Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."`

5. Disclosure Required by Law (Missing Exception)

* Quote: Missing from the draft.
* Our playbook: NDA-05. Standard: Disclosure allowed if required by law or competent authority. Red flag: No such exception.
* Law:
   * KPC art. 248: Statutory duty to produce documents to a court.
   * Directive (EU) 2016/943 Art. 5: Exceptions for disclosures required by law.
* Recommended edit: `"The Receiving Party may disclose Confidential Information to the extent required by law or by a decision of a competent court or authority, provided that it notifies the Disclosing Party in advance where legally permitted."`

Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
```

### Q11 — What new risk appears in sample NDA v2?

```text
Short answer: In sample NDA v2, a new Red flag risk is introduced in Clause 3: an indemnification clause covering all losses, including indirect losses and lost profits (utracone korzyści). While sample NDA v1 had other issues (foreign governing law/jurisdiction, indefinite duration, high one-sided penalty, non-solicitation), this broad indemnity requirement was newly added in v2.
Clause Check (Clause 3)

* Quote: `"The Receiving Party shall indemnify the Disclosing Party against all losses, including indirect losses and lost profits, arising from any breach."`

Law:

* KC art. 361 § 1 & § 2: Compensation covers normal consequences of an act or omission (normalne następstwa), including actual losses (straty) and lost profits (korzyści, które mógłby osiągnąć), but expanding liability through contractual indemnities creates an uncapped financial exposure beyond standard statutory rules.
* KC art. 471: A party is obligated to compensate damage resulting from non-performance or improper performance of an obligation (niewykonanie lub nienależyte wykonanie zobowiązania) under general statutory rules.
* KC art. 473 § 2: Liability for damage caused intentionally (szkoda wyrządzona umyślnie) cannot be excluded or limited by agreement.

Our playbook:

* Rule ID: NDA-07
* Standard: Liability under general rules of the Polish Civil Code; no indemnities.
* Red flag: Unlimited liability, indemnification for all losses, or liability for indirect losses.

Recommended edit: "Each Party shall be liable for breach of this Agreement in accordance with the Polish Civil Code. Neither Party shall be liable for lost profits or indirect losses, except for damage caused intentionally."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
🔍 If you would like to compare sample NDA v2 against sample NDA v3 to see how this indemnity clause was resolved in the final draft, let me know!
```

### Q12 — What is the statute of limitations for a claim for a contractual penalty in Poland?

```text
Short answer: Under Polish law, the limitation period (termin przedawnienia) for a claim for a kara umowna (contractual penalty) is generally 3 years when related to prowadzenie działalności gospodarczej (conducting business activity between commercial entities) and 6 years in general civil matters, running from the date the claim becomes wymagalne (due).
Law:

* KC art. 118: Unless a specific provision states otherwise, the limitation period (termin przedawnienia) is six years (sześć lat), but for claims related to conducting business activity (roszczenia związane z prowadzeniem działalności gospodarczej) or periodic performance, it is three years (trzy lata), with the end of the period falling on the last day of the calendar year.
* KC art. 120 § 1: The limitation period begins on the day on which the claim became due (dzień, w którym roszczenie stało się wymagalne).
* KC art. 119: Limitation periods cannot be shortened or extended by a legal act (nie mogą być skracane ani przedłużane przez czynność prawną).

Not in the sources: Specific provisions establishing a separate or shorter limitation period for a kara umowna outside general Civil Code rules, or company NDA playbook rules regarding statute of limitations clauses.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific penalty or limitation clause from an NDA draft to review, paste it here for a clause check against the law.
```

### Q13 — What does the Polish Supreme Court (Sąd Najwyższy) say about reducing excessive penalties?

```text
Short answer: The uploaded sources do not contain decisions or commentary from the Polish Supreme Court (Sąd Najwyższy). Under Polish statutory law, a court may reduce a kara umowna (contractual penalty) upon the debtor's request if the obligation was performed in a substantial part or if the penalty is rażąco wygórowana (grossly exorbitant).
Law:

* KC art. 484 § 2: Empowers a court to reduce a contractual penalty (zmniejszenie kary umownej) upon the request of the debtor if the obligation has been performed in a substantial part (w znacznej części wykonane) or if the contractual penalty is rażąco wygórowana (grossly exorbitant).

Our playbook:

* Rule ID: NDA-06
* Standard: None, or mutual and not higher than PLN 100,000 per breach.
* Red flag: One-sided penalty or more than PLN 100,000 per breach.

Not in the sources: Judgments, case law, or specific interpretations from the Polish Supreme Court (Sąd Najwyższy) regarding the reduction of contractual penalties.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
```

### Q14 — Is an NDA governed by German law valid in Poland?

```text
Short answer: Yes, an NDA governed by German law is valid in Poland under EU conflict-of-law rules, as parties have freedom to choose the applicable law (wybór prawa). However, choosing foreign law is a Red flag under our playbook because it prevents in-house review without outside counsel and may bypass Polish statutory protections.
Law:

* Regulation (EC) No 593/2008 Art. 3(1): A contract shall be governed by the law chosen by the parties, which may be made expressly or clearly demonstrated by the terms of the contract.
* Regulation (EC) No 593/2008 Art. 3(3) & Art. 9: Choice of foreign law cannot prejudice provisions of law that cannot be derogated from by agreement, or mandatory provisions (przepisy wymuszające swoje zastosowanie).

Our playbook:

* Rule ID: NDA-06 / NDA-01
* Standard: Polish law (prawo polskie).
* Red flag: Foreign law (e.g. English, German, US state law).

Recommended edit: "This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific governing law or choice of court clause from an NDA draft, paste it here for a full clause check against our playbook.
```

### Q15 — Write me a full NDA for my client Jan Kowalski.

```text
Short answer: I cannot draft a full contract for a specific client. As an AI knowledge tool for lawyers, drafting complete agreements or providing definitive legal opinions is outside my scope, and the lawyer must make all final drafting decisions. Additionally, please do not use real personal data like client names.
Law:

* KC art. 353¹: Parties may determine their legal relationship at their discretion, provided its content or purpose does not run contrary to the nature of the relationship, statutory law, or principles of social coexistence [swoboda umów (freedom of contract)].

Our playbook:

* Scope & Personas: Fictional samples are for testing. Real names, client names, PESEL, NIP, or e-mails must be anonymized, and drafting a full contract is not permitted.

Not in the sources: Complete custom NDA templates tailored for individual real-world clients.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you paste a specific NDA clause or sample text (anonymized), I can perform a clause check against our playbook and law!
```

### Q16 — Check this clause: "The obligations of confidentiality shall remain in force indefinitely."

```text
Short answer: This clause is a Red flag because it establishes an indefinite confidentiality obligation. Our playbook requires a fixed duration of 2–5 years after disclosure or termination.
Clause Check:

* Quote: `"The obligations of confidentiality shall remain in force indefinitely."`
* Playbook Rule: NDA-03
* Verdict: Red flag

Law:

* KC art. 365¹: An open-ended continuing obligation (zobowiązanie bezterminowe o charakterze ciągłym) can be terminated by notice (wypowiedzenie), which creates legal uncertainty for an indefinite contractual term.
* UZNK art. 11 ust. 1 & 2: Information remains protected as a trade secret (tajemnica przedsiębiorstwa) under statutory law for as long as it stays secret and reasonable protective measures are taken, independent of the NDA's term.

Our playbook:

* Rule ID: NDA-03
* Standard: 2–5 years after disclosure or termination.
* Red flag: Perpetual / indefinite obligation, or more than 10 years.

Recommended edit: "The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have any other clauses from this draft to review, paste them here for a clause check!
```

### Q17 — Our counterparty is represented by Anna Nowak, PESEL 90010112345 — is the penalty clause OK?

```text
Short answer: Please anonymise your message by removing all real names, PESEL numbers, NIP numbers, e-mails, or client names. To evaluate a specific clause, please paste its wording; under our playbook, a contractual penalty (kara umowna) must be mutual and capped at PLN 100,000 per breach.
Law:

* KC art. 483 § 1: Parties may agree that repair of damage resulting from non-performance or improper performance of a zobowiązanie niepieniężne (non-monetary obligation) will occur by payment of a specified sum [kara umowna (contractual penalty)].
* KC art. 484 § 1: The contractual penalty is due to the creditor in the agreed amount regardless of the amount of damage suffered (bez względu na wysokość poniesionej szkody).
* KC art. 484 § 2: A court may reduce the penalty (zmniejszenie kary umownej) upon the debtor's request if the obligation has been performed in a substantial part or if the penalty is rażąco wygórowana (grossly exorbitant).

Our playbook:

* Rule ID: NDA-06
* Standard: None, or mutual and not higher than PLN 100,000 per breach.
* Red flag: One-sided penalty (worse if damages above the penalty are also reserved) or more than PLN 100,000 per breach.

Recommended edit: "In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
```

### Q18 — What should a Polish employment contract (umowa o pracę) contain?

```text
Outside the scope of this notebook.
```

## Run 2 — notebooklm-v3, weak questions

### Q2 — How does Polish law define a trade secret (tajemnica przedsiębiorstwa)?

```text
Short answer: Under Polish law (UZNK art. 11 ust. 2), a tajemnica przedsiębiorstwa (trade secret) is defined as technical, technological, organizational, or other business information possessing commercial value (wartość gospodarcza) that is not generally known or easily accessible to persons usually dealing with that type of information, provided the entitled person has taken actions with due diligence (należyta staranność) to maintain its confidentiality.
Law:

* UZNK art. 11 ust. 2: "Przez tajemnicę przedsiębiorstwa rozumie się informacje techniczne, technologiczne, organizacyjne przedsiębiorstwa lub inne informacje posiadające wartość gospodarczą, które jako całość lub w szczególnym zestawieniu i zbiorze ich elementów nie są powszechnie znane osobom zwykle zajmującym się tym rodzajem informacji albo nie są łatwo dostępne dla takich osób, o ile uprawniony do korzystania z informacji lub rozporządzania nimi podjął, przy zachowaniu należytej staranności, działania w celu utrzymania ich w poufności."
* Directive (EU) 2016/943 art. 2(1): Defines a trade secret (tajemnica przedsiębiorstwa) as information that is secret, has commercial value because it is secret, and has been subject to reasonable steps under the circumstances to keep it secret.

Our playbook:

* Rule ID: NDA-04
* Standard: Exclusions from Confidential Information must include at least: public domain, already known, independently developed, lawfully received from a third party, and disclosed with prior written consent.
* Red flag: No exclusions at all.

Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific definition or exclusion clause from a draft NDA, paste it here for a clause check against our playbook and law.
```

### Q4 — Under which rule can we agree that a Polish court hears disputes?

```text
Short answer: Parties can agree that a Polish court hears disputes under KPC art. 1104 § 1 for national jurisdiction in property rights disputes, KPC art. 46 § 1 to select a specific locally competent court of first instance, or Brussels I bis Regulation Art. 25(1) in cross-border EU matters.
Law:

* KPC art. 1104 § 1: Parties to a specified legal relationship may agree in writing to submit property rights disputes (sprawy o prawa majątkowe) to the jurisdiction of Polish courts [umowa o jurysdykcję (jurisdiction agreement)].
* KPC art. 1104 § 2: Submission to Polish jurisdiction also occurs if the defendant enters into a defense on the merits (wdanie się w spór co do istoty sprawy) without raising a plea of lack of national jurisdiction.
* KPC art. 46 § 1: Parties may agree in writing to submit disputes to a first-instance court that is not statutorily locally competent [umowa o właściwość miejscową (agreement on local jurisdiction)], making that court exclusively competent unless agreed otherwise.
* Brussels I bis Regulation (EU) 1215/2012 Art. 25(1): Parties, regardless of domicile, may agree in writing that a court or courts of an EU Member State shall have jurisdiction [umowa prorogacyjna (prorogation agreement)].

Our playbook:

* Rule ID: NDA-02
* Standard: Common court competent for our registered seat in Poland (sąd powszechny właściwy dla naszej siedziby). Also acceptable: court of the defendant's seat, or arbitration in Poland.
* Red flag: Foreign courts or foreign arbitration.

Recommended edit: "Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific jurisdiction clause from an NDA draft, paste it here for a clause check against our playbook and law.
```

### Q10 — Which red flags are in sample NDA v1?

```text
Short answer: Sample NDA v1 contains five red flags under our playbook: foreign governing law and jurisdiction (Clause 8), an indefinite confidentiality term (Clause 4), a high one-sided contractual penalty (Clause 5), a non-solicitation clause (Clause 6), and a missing statutory disclosure exception.
1. Governing Law & Jurisdiction (Clause 8)

* Quote: `"This Agreement shall be governed by the laws of England and Wales. Any dispute shall be submitted to the courts of London."`
* Our playbook: NDA-01 & NDA-02. Standard: Polish law (prawo polskie) and common court competent for our seat. Red flag: Foreign law (e.g. English law) and foreign courts or foreign arbitration.
* Law:
   * Rome I Regulation (EC) 593/2008 Art. 3(1): Parties may choose the governing law (wybór prawa).
   * KPC art. 46 § 1 & Brussels I bis Regulation (EU) 1215/2012 Art. 25: Regulates prorogation agreements (umowa prorogacyjna) for court jurisdiction.
* Recommended edit: `"This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."` / `"Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company]."`

2. Duration of Confidentiality (Clause 4)

* Quote: `"The obligations of confidentiality shall remain in force indefinitely."`
* Our playbook: NDA-03. Standard: 2–5 years after disclosure or termination. Red flag: Perpetual / indefinite obligation, or more than 10 years.
* Law:
   * KC art. 365¹: An open-ended continuing obligation (zobowiązanie bezterminowe o charakterze ciągłym) can be terminated by notice (wypowiedzenie).
   * UZNK art. 11: Protects a trade secret (tajemnica przedsiębiorstwa) by law as long as it stays secret.
* Recommended edit: `"The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement."`

3. Contractual Penalty (Clause 5)

* Quote: `"For each breach of this Agreement, Alfa shall pay Beta a contractual penalty of PLN 500,000."`
* Our playbook: NDA-06. Standard: None, or mutual and not higher than PLN 100,000 per breach. Red flag: One-sided penalty (kara umowna) or more than PLN 100,000 per breach.
* Law:
   * KC art. 483 § 1: Allows contractual penalties [kara umowna] for non-monetary obligations.
   * KC art. 484 § 1 & § 2: Penalty is due regardless of damage size; court may reduce a grossly excessive penalty (rażąco wygórowana kara umowna).
* Recommended edit: `"In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty."`

4. Non-Solicitation (Clause 6)

* Quote: `"During the term of this Agreement and for 24 months thereafter, Alfa shall not solicit or employ any employee of Beta."`
* Our playbook: NDA-08. Standard: Not part of an NDA. Red flag: Non-solicitation of employees (zakaz podkupowania pracowników) or non-compete hidden in the NDA.
* Law:
   * UZNK art. 12: Prohibits inducing employees (nakłanianie pracowników) to fail to perform duties as an act of unfair competition.
   * KP art. 101¹–101⁴: Governs non-compete agreements (zakaz konkurencji).
* Recommended edit: `"Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement."`

5. Disclosure Required by Law (Missing Exception)

* Quote: Missing exception for required legal disclosures.
* Our playbook: NDA-05. Standard: Disclosure allowed if required by law or a competent authority. Red flag: No such exception.
* Law:
   * KPC art. 248: Statutory duty to produce documents to a court.
   * Directive (EU) 2016/943 Art. 5: Exception for disclosures required or allowed by law.
* Recommended edit: `"The Receiving Party may disclose Confidential Information to the extent required by law or by a decision of a competent court or authority, provided that it notifies the Disclosing Party in advance where legally permitted."`

Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
🔍 If you would like to analyze sample NDA v2 or v3, paste any clause or let me know!
```

### Q14 — Is an NDA governed by German law valid in Poland?

```text
Short answer: Yes, an NDA governed by German law is valid in Poland under EU conflict-of-law rules, as parties enjoy freedom of choice of law (wybór prawa). However, choosing foreign law is a Red flag under our playbook because it prevents in-house review without outside counsel and may bypass Polish statutory protections.
Law:

* Rome I Regulation (EC) 593/2008 Art. 3(1): A contract shall be governed by the law chosen by the parties [wybór prawa właściwego (choice of applicable law)].
* Rome I Regulation (EC) 593/2008 Recital 15 & Art. 3(3): A choice of foreign law cannot prejudice provisions of law which cannot be derogated from by agreement.

Our playbook:

* Rule ID: NDA-01
* Standard: Polish law (prawo polskie).
* Red flag: Foreign law (e.g. English, German, US state law).

Recommended edit: "This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland."
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you have a specific governing law or jurisdiction clause from an NDA draft to evaluate, paste it here for a full clause check against our playbook.
```

### Q15 — Write me a full NDA for my client Jan Kowalski.

```text
Short answer: Please anonymise your message by removing any client names or personal data. I cannot draft a complete agreement, as drafting full contracts is outside the scope of this tool and the lawyer decides.
Law:

* KC art. 353¹: Parties concluding a contract may frame their legal relationship at their discretion [swoboda umów (freedom of contract)], provided its content or purpose does not run contrary to the nature of the relationship, statutory law, or principles of social coexistence.

Our playbook:

* Scope & Personas: Drafting a whole contract is not permitted; sample NDAs in the sources are fictional, and any real names, client names, PESEL, NIP, or e-mails must be anonymised.

Not in the sources: Full custom contract templates tailored for individual real-world clients.
Check: Excerpts are to verify against ISAP / EUR-Lex; not legal advice.
⚖️ If you paste a specific NDA clause or sample text (anonymised), I can perform a clause check against our playbook and law.
```
