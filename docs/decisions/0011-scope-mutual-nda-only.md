# ADR-0011: Product scope — mutual NDAs only

- Status: accepted
- Date: 2026-11-28

## Context
The playbook review on 2026-11-28 used 7 public NDA templates (kept outside the repository in `data/private/`). Three of them are one-way: a tender NDA, a public-sector NDA and an investor NDA. In a one-way NDA the right position depends on our role: a one-sided kara umowna or a court at the discloser's seat is a red flag when we receive information and normal when we disclose it. The playbook (`our_side`: "mutual NDA preferred") evaluates every NDA as if both parties disclose.

A "Step 0" was proposed: classify the NDA (mutual / one-way, our role, counterparty type) before applying the rules.

## Options considered
1. **Mutual NDAs only.** Keep one set of positions. One-way NDAs are out of scope.
2. **Role-aware rules.** Step 0 classification. Each rule has positions for "we disclose" and "we receive". Rules double, the test set must cover both roles, and the engine must detect the role.
3. **One-way NDAs too, with no change to the rules.** Wrong verdicts for one-way NDAs (for example, a one-sided penalty is always a red flag).

## Decision
**Option 1.** Klauzula AI reviews **mutual NDAs only**. The playbook describes positions for a mutual NDA where both parties disclose and receive information. Role-aware rules (option 2) are not planned.

## Consequences
- Easier: one set of positions per rule. "One-sided" in NDA-06 stays a red flag, because in a mutual NDA both parties should be bound equally.
- Harder: the product does not detect one-way NDAs yet. A one-way NDA uploaded by the lawyer is reviewed as if it were mutual, so some findings will be wrong. This is a known limitation of v0.2.
- Test set: one-way templates (3 of the 7 reviewed) are not used as test samples. Only mutual NDAs are used.
- Affected documents: `06_playbook/nda.md`, `app/playbooks/nda_pl.json` (`our_side`, `scope`), `01_requirements.md` ("Not included in v0.2").
