# ADR-0012: Our company is defined in the playbook

- Status: accepted
- Date: 2026-11-28

## Context
A mutual NDA (ADR-0011) is reviewed from our company's position, but the product does not know which of the two parties is ours. Rule NDA-02 (playbook 0.4.0) accepts a court at our seat and treats a Polish court at the counterparty's seat as Review. Without knowing our company, the rule-based engine marks any "court competent for the seat of [party]" as OK. In the test sample `nda_pl_cooperation.txt` this is wrong: the court is at the counterparty's seat. The Claude mode also has to guess.

## Options considered
1. **Field in the interface.** The lawyer types the company name; the browser remembers it.
2. **In the playbook.** The JSON playbook has an `our_company` block: name, aliases, seat.
3. **Choice from the parties found.** The parser reads the parties from the preamble and the lawyer clicks on theirs.

## Decision
**Option 2.** `app/playbooks/nda_pl.json` has an `our_company` block: `name`, `aliases` (how contracts refer to us, e.g. "Alfa"), `seat` (city). The playbook is the company's own document, so the company it belongs to is part of it. For the public demo it is the fictional **Alfa Logistics sp. z o.o.** — the same company as "our company" in every test sample.

## Consequences
- Easier: NDA-02 in the rule-based engine compares the court's seat with our name and aliases (ours → OK; another party, the Disclosing Party, "Spółka" → Review). The Claude mode gets `our_company` with the playbook and the prompt says how to use it (prompt-v2).
- Harder: changing the company means editing the playbook (JSON and Markdown). Demo visitors cannot enter their own company; a contract between other companies is reviewed as if Alfa were a party, and NDA-02 shows Review.
- One company per playbook: a second company needs its own playbook file.
- Affected documents: `06_playbook/nda.md`, `app/playbooks/nda_pl.json`, `skills/nda-review/SKILL.md`, `04_ai_prompts.md`, `01_requirements.md` (FR-020), `03_architecture.md`.
