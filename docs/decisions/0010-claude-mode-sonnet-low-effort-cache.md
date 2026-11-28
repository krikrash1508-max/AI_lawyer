# ADR-0010: Claude mode — Claude Sonnet 5.5 at effort `low`, with result and prompt caching

- Status: proposed
- Date: 2026-11-28
- Supersedes: [ADR-0004](0004-prototype-stack.md) in the part "model of the Claude mode" (`claude-opus-5-5`); the rest of ADR-0004 stays
- Related: [ADR-0009](0009-rag-notebooklm-and-bm25.md) (keyword search — the limit this ADR starts to address), [ADR-0008](0008-demo-hosting-render.md) (public demo); [04_ai_prompts.md](../04_ai_prompts.md) prompt-v1

## Context
The rule-based mode (`app/engine/rules.py`) matches words with regular expressions: a clause worded differently from the patterns (synonyms, other order, Polish wording) is missed. Checking **by meaning** needs the Claude mode (`app/engine/llm.py`), which already sends the whole masked contract with the playbook. But it used `claude-opus-5-5` at effort `high` — about $0.14 per NDA, too expensive for a public demo.

Estimate per NDA: ~4.5K input tokens (SKILL.md + playbook + contract), 3–6K output tokens. Prices per 1M tokens (input / output), November 2026.

## Options considered
| Option | ≈ per NDA | Pros | Cons |
|--------|-----------|------|------|
| A. Claude Opus 5.5, effort `high` (as is) | ~$0.14 | Highest quality | Most expensive |
| **B. Claude Sonnet 5.5, effort `low` + caching** | **~$0.04, repeats $0** | Reads context; enough for "find clause → classify → quote"; no code rewrite | Quality to be measured on the test set |
| C. Claude Haiku 5.5, effort `low` | ~$0.002 | Cheapest | Higher risk of misses on legal nuance |
| D. OpenAI (GPT-6.2 Sol / GPT-6 Luna) | ~$0.04 / ~$0.002 | Same prices as B / C | Rewrite `llm.py` and the prompt, second key; EU processing for the API not confirmed |
| E. Hybrid: rules first, LLM only for unclear rules | ÷5–10 | Cheapest LLM traffic | More code; postponed |

## Decision
Option **B**:
1. Default model `claude-sonnet-5-5`, effort `low` (both can be changed with `AI_LAWYER_MODEL` / `AI_LAWYER_EFFORT` without code changes). Server-side refusal fallback stays (`fallbacks: "default"`).
2. **Result cache:** the findings for the same masked contract, model, effort, prompt and playbook are kept in server memory (up to 200 entries) — a repeated review costs nothing. Only masked text is used for the key; the cache is lost on restart.
3. **Prompt caching:** the system prompt (SKILL.md + playbook) is marked `cache_control: ephemeral` — repeated reads within 5 minutes are billed at a fraction of the input price.
4. The playbook sent to the model leaves out `keywords` (used only by the BM25 search) to save input tokens.

## Consequences
- Easier: checking by meaning at roughly 1/3–1/4 of the previous price; demo samples reviewed again are free.
- NFR-001 holds: only masked text is sent and kept in the cache; the cache is in memory, not on disk.
- Harder: quality of `low` effort is not yet measured — prompt-v1 must be run on the test set (04_ai_prompts.md) for Sonnet 5.5 `low`; if it misses red flags, raise effort to `medium` via `AI_LAWYER_EFFORT`.
- Open: the public demo on Render does not install `anthropic` and has no key, so it still runs the rule-based mode. Enabling it (key as a Render secret, spend limit in the Anthropic Console, daily limit per visitor) is a separate step.
- Open: option E (hybrid) — revisit after measuring quality and real traffic.
