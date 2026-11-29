# 2026-11-29 — Track changes: list items, new clauses with headings, joined paragraphs

- Participants: project author, Claude (technical writer)
- Goal: fix what the author found when checking the contract with track changes in Word: how an added exclusion, a new clause and a new list item look to the counterparty.

## Result
All changes are on the public demo https://klauzula-ai.onrender.com (last merge `e9685b5`); not released yet, part of the coming 0.8.0.

| # | Author's finding (Word) | Change | Commit / merge | Requirement / prompt |
|---|---|---|---|---|
| 1 | NDA-04: "independently developed" was put into the **lead-in sentence** of clause 3, and Word showed the whole sentence deleted and inserted again | Edits mark **only the words that differ** (word-level diff, numbers like "500,000" kept whole, a rewrite of > 60 % stays one replacement); a new list item becomes its own paragraph; a pure insertion lands at its exact position. Prompt: a missing item is added as the **next item of the list** ("(e)"), the lead-in is not rewritten | `ae4c93c`, `6981d2c` / merge `3709815` | FR-025; **prompt-v4.1** |
| 2 | A new section must go **before the signatures / "IN WITNESS WHEREOF…"** and have a **title** after its number | New module `app/engine/new_clause.py`: heading "<number> <title>" in the contract's style ("8. Personal Data", "§ 8. DANE OSOBOWE"); numbered after the last clause, several new clauses one after another; a numbered signature clause moves down; more signature cues ("Executed…", "As witness", "Podpisy Stron"…). Title: field `clause_title` (Claude mode) or playbook `heading` EN/PL (rule-based). Found on the way: a **second new clause was rejected** as "overlaps another accepted edit" — fixed | `23e5adc`, `fa5ff4d` / merge `bd805e5` | FR-025; **prompt-v4.2**; playbook 0.6.0 |
| 3 | A new item between two quoted items **joined "(c) …,(d) …" in one paragraph** ("Deleted: ¶") | Edits are compared **paragraph by paragraph** (lines matched by similarity, list labels ignored): a paragraph end is never deleted inside an edit; a renumbered item changes only its letter ((d) → (e)); a one-line edit over two paragraphs keeps them | `524bcd3` / merge `e9685b5` | FR-025 |

Documents: `01_requirements.md` 0.9.1 → 0.10.1, `03_architecture.md` 0.11.0 → 0.12.1, `04_ai_prompts.md` 0.10.1 → 0.11.0 (prompt-v4.1, prompt-v4.2), `06_playbook/nda.md` + `app/playbooks/nda_pl.json` 0.5.3 → 0.6.0 (`heading` per rule), `CHANGELOG.md` (Unreleased). Autotests: 46 → 55, all pass.

## Verification
| # | Where | How | Result |
|---|---|---|---|
| 1 | Local | 55 autotests, incl. the three cases above on a .docx with indented list items | ✅ |
| 2 | Local | Demo .docx files sent to the author: clause 3 with a new item (e); two new clauses before "IN WITNESS WHEREOF"; the joined (c)+(d) case | ✅ generated; opened in Word by the author ⬜ |
| 3 | Render | Playbook version 0.6.0 served after merge `bd805e5` | ✅ |
| 4 | Render | `/api/contract` (no LLM) with the (c)+(d) case: no paragraph end deleted | ✅ live after merge `e9685b5` |
| 5 | Render, Claude mode | Real contract → review → download | ⬜ not run (saves the daily Claude limit) |

## Key takeaways
- The model's quote is often bigger than the change: placing the whole new text over the whole quote looks like a rewrite to the counterparty. The server must compute the minimal change itself; the prompt alone is not enough.
- In .docx text one line = one paragraph. Any change that runs across a line break deletes a paragraph mark, and Word joins the paragraphs. So diff by paragraphs first, then by words.
- Headings and numbering of new clauses are safer on the server than in the model: the model does not know which of its new clauses the lawyer will accept.
- Real Word documents keep finding cases our samples miss: test on the author's real templates (kept outside git).

## Decisions
- The heading of a new clause is the **first line of the edit text**, so the lawyer sees and can change it on the card; the server renumbers it on download.
- The title comes from the model (`clause_title`) or the playbook `heading` (EN/PL by the contract's language).
- A new list item is added at the place the model proposes; renumbering of later items is shown as a letter change only.

## Tasks
- [ ] Open the three demo .docx files in Word and confirm how the revisions look — author — before the demo
- [ ] Run a real contract in Claude mode on the demo (prompt-v4.2): exclusions as a new item, new clauses with titles before the signatures — author / Claude — next session
- [ ] Check the Polish titles of new clauses in the playbook (`heading.pl`) — Polish lawyer (radca prawny) — before release 0.8.0
- [ ] Lists numbered automatically by Word (`numPr`, no "(a)" in the text): the model may type "(e)" and the letter doubles — handle if real contracts need it — Claude — after 0.8.0
- [ ] Headings like "Article 8" are not recognised as clause headings — Claude — after 0.8.0
- [ ] Release 0.8.0, git tag `v0.8.0` — author + Claude — next session
- [ ] Delete merged branches (`fix/minimal-edits-list-items`, `feat/new-clause-heading`, `fix/list-items-by-paragraph` and older) — author — any time
