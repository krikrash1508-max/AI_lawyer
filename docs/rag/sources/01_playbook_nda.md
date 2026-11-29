---
title: "NDA — company playbook (Poland)"
version: 0.6.1
status: draft
owner: TBD
updated: 2026-11-29
---

# NDA — company playbook (Poland) — readable form

Generated from `app/playbooks/nda_pl.json` by `python3 app/build_rag_sources.py` — do not edit by hand.
Status: draft — example rules, must be validated by a Polish attorney-at-law. References to Polish and EU law are examples for the prototype and must be verified by a Polish attorney-at-law.

Scope: Mutual NDAs only (ADR-0011). A one-way NDA is out of scope and is reviewed as if it were mutual.

Our company: Alfa Logistics sp. z o.o. (also: Alfa Logistics, Alfa), seat: Warsaw. Fictional company for the public demo and the test set (ADR-0012). Replace with your company before a pilot.

## NDA-01 — Governing law

Rule: Polish law. If the contract has no governing law clause and both parties have their seat in Poland, Polish law applies anyway (Rome I art. 4) — Review: confirm the seats and add the clause.

Red flag: Foreign law (e.g. English, German, US state law).

Why it matters: Foreign law means our lawyers cannot assess the contract without outside counsel, and Polish mandatory rules (e.g. reduction of a contractual penalty) may not protect us.

Legal basis (to verify): Rome I Regulation (EC) 593/2008, art. 3 — the parties choose the governing law; art. 4 — applicable law in the absence of choice.

Recommended edit: This Agreement shall be governed by and construed in accordance with the laws of the Republic of Poland.

Keywords: EN — governing law, applicable law, choice of law, laws of, construed in accordance with, Rome I; PL — prawo właściwe, wybór prawa, prawo polskie, podlega prawu, Rzym I.

## NDA-02 — Jurisdiction / disputes

Rule: Common court competent for our registered seat in Poland. Also acceptable: the court of the defendant's seat, or arbitration in Poland (e.g. the Court of Arbitration at the Polish Chamber of Commerce or the Lewiatan Court of Arbitration). A Polish common court at the counterparty's seat is Review.

Red flag: Foreign courts or foreign arbitration.

Why it matters: A foreign court or arbitration makes any dispute slow and expensive; a court at our seat keeps enforcement simple.

Legal basis (to verify): Polish Code of Civil Procedure, art. 46 § 1 — written choice of court between parties in Poland; for cross-border cases: Brussels I bis Regulation (EU) 1215/2012, art. 25 and Code of Civil Procedure, art. 1104 (choice of Polish courts); art. 1105 — choice of foreign courts (red flag).

Recommended edit: Any disputes arising out of this Agreement shall be resolved by the common court competent for the registered seat of [Our Company].

Keywords: EN — jurisdiction, court, disputes, arbitration, choice of court, prorogation; PL — sąd właściwy, jurysdykcja, spór, sąd powszechny, umowa prorogacyjna, Bruksela I bis.

## NDA-03 — Duration of confidentiality

Rule: 2–5 years after disclosure or termination.

Red flag: Perpetual / indefinite obligation, or more than 10 years.

Why it matters: A perpetual obligation never lets us close the file; in Polish law an open-ended continuing obligation can be terminated by notice, so 'indefinite' wording also creates uncertainty. A trade secret is protected by law as long as it stays secret anyway.

Legal basis (to verify): Polish Civil Code, art. 365¹ — an open-ended continuing obligation can be terminated by notice; Polish Act on Combating Unfair Competition, art. 11 — trade secret.

Recommended edit: The obligations of confidentiality shall survive for a period of three (3) years following the termination or expiry of this Agreement.

Keywords: EN — duration, term, indefinite, perpetual, survive, termination by notice, trade secret; PL — czas trwania, bezterminowe, zobowiązanie ciągłe, wypowiedzenie, tajemnica przedsiębiorstwa.

## NDA-04 — Exclusions from Confidential Information

Rule: At least: public domain, already known, independently developed, lawfully received from a third party, and disclosed with the prior written consent of the Disclosing Party. Two to four of these items (e.g. no 'independently developed') is Review. Only one item (e.g. only the public-domain exclusion) is a Red flag, not Review. A duty to prove an exclusion (e.g. 'as the Receiving Party can show') is acceptable.

Red flag: No exclusions, or only one (e.g. only the public-domain exclusion).

Why it matters: Without exclusions we could breach the NDA by using information that is public, already ours or received lawfully from someone else.

Legal basis (to verify): Polish Act on Combating Unfair Competition, art. 11 sec. 2 — definition of a trade secret (information not generally known, protected by reasonable steps).

Recommended edit: Confidential Information shall not include information which: (a) is or becomes publicly available other than through a breach of this Agreement; (b) was lawfully known to the Receiving Party before disclosure; (c) is independently developed by the Receiving Party; (d) is lawfully received from a third party without a duty of confidentiality; or (e) is disclosed with the prior written consent of the Disclosing Party.

Keywords: EN — exclusions, confidential information, publicly available, generally known, independently developed, trade secret; PL — wyłączenia, informacje poufne, powszechnie znane, tajemnica przedsiębiorstwa, należyta staranność.

## NDA-05 — Disclosure required by law

Rule: Disclosure allowed if required by law or a competent authority, with prior notice where lawful.

Red flag: None. A missing exception is Review: add the clause.

Why it matters: Courts and authorities can order us to disclose documents; without this exception obeying the law would be a breach of the NDA.

Legal basis (to verify): Statutory duties to disclose, e.g. Polish Code of Civil Procedure, art. 248 (duty to produce documents to the court).

Recommended edit: The Receiving Party may disclose Confidential Information to the extent required by law or by a decision of a competent court or authority, provided that it notifies the Disclosing Party in advance where legally permitted.

Keywords: EN — required by law, court order, competent authority, disclosure, produce documents; PL — obowiązek ujawnienia, przedstawienie dokumentu, sąd, organ, wymagają przepisy.

## NDA-06 — Contractual penalty

Rule: None, or mutual and not higher than PLN 100,000 per breach.

Red flag: One-sided penalty (worse if damages above the penalty are also reserved) or more than PLN 100,000 per breach.

Why it matters: A contractual penalty is due without proving damage, so a high or one-sided penalty is a real financial exposure; if the contract also reserves damages above the penalty, the paying party bears both. The court may reduce a grossly excessive penalty, but only in a dispute.

Legal basis (to verify): Polish Civil Code, art. 483–484 — contractual penalty; art. 484 § 1 — damages above the penalty only if the contract reserves them; art. 484 § 2 — the court may reduce a grossly excessive penalty.

Recommended edit: In the event of a breach of this Agreement, the breaching Party shall pay the other Party a contractual penalty of PLN 50,000 per breach. The aggrieved Party may claim damages exceeding the contractual penalty.

Keywords: EN — contractual penalty, liquidated damages, penalty amount, reduction, grossly excessive, damages exceeding the penalty; PL — kara umowna, zmniejszenie kary, rażąco wygórowana, odszkodowanie, zobowiązanie niepieniężne, odszkodowanie uzupełniające.

## NDA-07 — Liability and indemnities

Rule: Liability under general rules of the Polish Civil Code; no indemnities. No liability clause at all is OK: the Civil Code applies.

Red flag: Unlimited liability, indemnification for all losses, or liability for indirect losses.

Why it matters: An indemnity or liability for indirect losses and lost profits goes beyond what the Civil Code would give the other party and can exceed the value of the deal.

Legal basis (to verify): Polish Civil Code, art. 471 — contractual liability; art. 361 — adequate causation and scope of damage (incl. lost profits); art. 473 § 2 — liability for intentional damage cannot be excluded.

Recommended edit: Each Party shall be liable for breach of this Agreement in accordance with the Polish Civil Code. Neither Party shall be liable for lost profits or indirect losses, except for damage caused intentionally.

Keywords: EN — liability, indemnity, damages, lost profits, indirect loss, causation, intentional damage; PL — odpowiedzialność, odszkodowanie, szkoda, utracone korzyści, normalne następstwa, niewykonanie zobowiązania, szkoda wyrządzona umyślnie.

## NDA-08 — Non-solicitation / non-compete

Rule: Not part of an NDA.

Red flag: Non-solicitation of employees or non-compete hidden in the NDA.

Why it matters: A non-solicitation or non-compete limits our business beyond confidentiality and is easy to miss inside an NDA; it belongs in the main commercial agreement.

Legal basis (to verify): Polish Act on Combating Unfair Competition, art. 12 — inducing employees to breach duties; Polish Labour Code, art. 101¹–101⁴ — non-compete with employees.

Recommended edit: Delete the clause. Non-solicitation, if needed, belongs in the main commercial agreement.

Keywords: EN — non-solicitation, non-compete, employees, inducing, unfair competition; PL — zakaz konkurencji, nakłanianie pracowników, czyn nieuczciwej konkurencji, pracodawca.

## NDA-09 — Return or destruction of information

Rule: Return or destroy on request or at termination. An exception for copies that must be kept by law is acceptable but not required: a return / destruction clause without it is OK.

Red flag: None. No return / destruction clause at all is Review: add the clause.

Why it matters: Without a return / destruction clause the other party may keep our information after the talks end.

Legal basis (to verify): Polish Civil Code, art. 353¹ — freedom of contract; statutory retention duties (e.g. accounting records).

Recommended edit: Upon the Disclosing Party's written request or termination of this Agreement, the Receiving Party shall return or destroy all Confidential Information, except copies it is required to retain by law.

Keywords: EN — return, destroy, destruction, freedom of contract, retention; PL — zwrot, zniszczenie, swoboda umów, przechowywanie.

## NDA-10 — Personal data (GDPR)

Rule: Clause on personal data under Regulation (EU) 2016/679, or a statement that no personal data is shared.

Red flag: None. A missing clause is Review: add the clause, or a statement that no personal data is shared.

Why it matters: If personal data is exchanged, GDPR requires a legal basis and, for processing on our behalf, a data processing agreement.

Legal basis (to verify): GDPR — Regulation (EU) 2016/679, art. 6 and 28; Polish Personal Data Protection Act of 10 May 2018.

Recommended edit: If Confidential Information includes personal data, the Parties shall process it in accordance with Regulation (EU) 2016/679 (GDPR) and, where required, conclude a data processing agreement.

Keywords: EN — personal data, GDPR, processor, data processing agreement, lawfulness of processing; PL — dane osobowe, RODO, podmiot przetwarzający, umowa powierzenia, przetwarzanie.
