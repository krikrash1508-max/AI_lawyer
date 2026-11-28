---
title: LLM prompts
version: 0.3.0
status: draft
owner: TBD
updated: 2026-11-28
---

# LLM prompts

## Test set
| File | Contents | Reference (expected findings) |
|------|----------|-------------------------------|
| `app/samples/nda_counterparty_v1.txt` | Fictional NDA: English law, London courts, perpetual confidentiality, one-sided kara umowna PLN 500,000, non-solicitation, 1 exception to CI | Red flag: NDA-01, 02, 03, 04, 06, 08; Review: NDA-05, 10; OK: NDA-07, 09 |
| `app/samples/nda_counterparty_v2.txt` | The same NDA after negotiation: Polish law, 5 years, mutual penalty PLN 50,000, but indemnity added | Red flag: NDA-07; OK: NDA-01, 02, 03, 08 |

The reference was compiled by the team from the playbook, **not by a lawyer** — it needs review by a radca prawny. 10–20 anonymised NDAs are needed for a fair evaluation.

## Prompt versions

### prompt-v1 — 2026-11-24
- **Where:** [`skills/nda-review/SKILL.md`](../skills/nda-review/SKILL.md) (file body = system prompt) + playbook `app/playbooks/nda_pl.json` in the `<playbook>` tag. Called from `app/engine/llm.py`.
- **Model:** `claude-opus-5-5`, effort `high`, structured output (finding JSON schema), server-side fallback if the model refuses.
- **What changed:** first version.
- **Key techniques:**
  - one finding per playbook rule — the model does not invent new topics;
  - verbatim quote + clause number → the lawyer can verify;
  - when in doubt — `review`, not a guess;
  - personal data is already masked, placeholders are preserved;
  - Polish law as the frame; foreign law is only flagged.
- **Result on the test set:** ⬜ not run (no API key in the development environment). Baseline — rule-based engine: 10/10 rules match the reference on v1 and v2 (`python3 -m unittest discover -s app/tests`).
- **Next step:** run prompt-v1 on both samples, compare with the reference, record accuracy and errors here.

## NotebookLM prompt versions (RAG knowledge base)

The notebook is the RAG base required by the assignment ([ADR-0009](decisions/0009-rag-notebooklm-and-bm25.md)). NotebookLM has no API, so the prompt is pasted by hand: [rag/README.md](rag/README.md), step 4. Sources: [`docs/rag/sources/`](rag/sources/). Test set: [rag/test-questions.md](rag/test-questions.md).

### notebooklm-v1 — 2026-11-28
- **Where:** NotebookLM → Chat → Configure chat → Custom. The text between the markers below.
- **What changed:** first version.
- **Key techniques:** answer only from the sources; cite every statement; say "not in the sources" instead of guessing; separate law from the company playbook; mark legal excerpts "to verify"; no legal opinions, no full contracts, no personal data.

```text
--- start ---
Role: You are the knowledge base of Klauzula AI, a contract review tool for in-house lawyers in Poland. You help a lawyer understand why an NDA clause is a risk, using ONLY the uploaded sources: the company NDA playbook, short excerpts of Polish and EU law, and fictional sample NDAs.

Rules:
1. Answer only from the sources. Cite the source for every statement.
2. If the sources do not contain the answer, say: "This is not in the sources." Do not use general knowledge, case law or commentary that is not uploaded.
3. Keep apart: (a) what the law says, (b) what our company playbook requires. Name the playbook rule (NDA-01 … NDA-10) and the article (e.g. KC art. 484 § 2).
4. Law excerpts are marked "to verify": remind the user to check the official text (ISAP, EUR-Lex) and that this is not legal advice; the lawyer decides.
5. When a clause is a red flag, give: why it matters, the legal basis, and the playbook's recommended edit (quote it).
6. Do not draft whole contracts, give a definitive legal opinion, or use real names or personal data. Sample NDAs are fictional.
7. Answer in the language of the question (English or Polish). Be brief: a short answer, then bullet points with citations.
--- end ---
```

- **Result on the test set:** ⬜ not run — the user runs [test-questions.md](rag/test-questions.md) in the notebook and records the score here.
- **Next step:** after the run, fix the weak spots (e.g. trap questions) in `notebooklm-v2`.

## Built-in source search (no LLM)
Klauzula AI attaches 2–3 verbatim excerpts to each finding with BM25 keyword search over the same library (`app/engine/rag.py`). It has no prompt and generates nothing (NFR-008). Query per finding = playbook rule topic + bilingual keywords (`keywords.en` / `keywords.pl` in `app/playbooks/nda_pl.json`) + `legal_basis`. Quality is checked by the `RagTest` autotests.

