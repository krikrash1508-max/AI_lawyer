"""Claude mode: review clauses against the playbook with an LLM.

Enabled only when the `anthropic` package is installed and credentials are available
(ANTHROPIC_API_KEY or `ant auth login`). Text is masked before it is sent.
Instructions for the model live in skills/nda-review/SKILL.md (prompt-v3 in docs/04_ai_prompts.md).
Edits are drafted over the counterparty's own text; the server checks them against the playbook
(edit_warning) — the model never has the last word on numbers.

Cost (ADR-0010): Claude Sonnet 5.5 at effort "low"; the system prompt is prompt-cached, and the
findings for an identical masked contract are kept in memory, so a repeated review is free.
"""
import copy
import hashlib
import json
import os
import re
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_PATH = ROOT / "skills" / "nda-review" / "SKILL.md"
MODEL = os.environ.get("AI_LAWYER_MODEL", "claude-sonnet-5-5")
EFFORT = os.environ.get("AI_LAWYER_EFFORT", "low")
CACHE_SIZE = 200  # reviews kept in memory (masked text only, lost on restart)
_cache = OrderedDict()

EDIT_TYPES = ["fill_blank", "amend", "add_clause", "delete", "none"]

FINDING_SCHEMA = {
    "type": "object",
    "properties": {
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "rule_id": {"type": "string"},
                    "level": {"type": "string", "enum": ["risk", "review", "ok"]},
                    "missing": {"type": "boolean"},
                    "clause_ref": {"type": ["string", "null"]},
                    "quote": {"type": "string"},
                    "explanation": {"type": "string"},
                    "suggested_edit": {"type": "string"},
                    "edit_type": {"type": "string", "enum": EDIT_TYPES},
                    "note_for_counterparty": {"type": "string"},
                },
                "required": ["rule_id", "level", "missing", "clause_ref", "quote", "explanation", "suggested_edit",
                             "edit_type", "note_for_counterparty"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["findings"],
    "additionalProperties": False,
}


_NUM_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
              "nine": 9, "ten": 10, "dwa": 2, "dwóch": 2, "trzy": 3, "trzech": 3, "cztery": 4, "czterech": 4,
              "pięć": 5, "pięciu": 5}
_YEARS_RE = re.compile(r"\((\d+)\)\s*(?:years?|lat[a]?)\b|\b(\d+)\s*(?:years?|lat[a]?)\b|\b(" + "|".join(_NUM_WORDS)
                       + r")\b(?:\s*\(\d+\))?\s*(?:years?|lat[a]?)\b", re.I)
_PLN_RE = re.compile(r"(?:PLN|zł|złotych)\s*(\d[\d\s.,]*\d|\d)|(\d[\d\s.,]*\d|\d)\s*(?:PLN|zł|złotych)", re.I)
_BLANK_RE = re.compile(r"_{3,}|\[\s*●?\s*\]|\[●|…\s*(?:years?|lat)", re.I)


def edit_warning(rule_id, edit):
    """Server-side check of a model-drafted edit against the playbook's numbers (prompt-v3).

    Returns a short warning for the lawyer, or "" when nothing is wrong. Only NDA-03 (2–5 years)
    and NDA-06 (penalty ≤ PLN 100,000) have numeric limits; a blank left in any edit is flagged.
    """
    if not edit:
        return ""
    if _BLANK_RE.search(edit):
        return "The edit still contains a blank — fill it in before sending."
    if rule_id == "NDA-03":
        years = [int(a or b or _NUM_WORDS[c.lower()]) for a, b, c in _YEARS_RE.findall(edit)]
        bad = [y for y in years if not 2 <= y <= 5]
        if bad:
            return "The edit mentions {} years — outside the playbook's 2–5 years.".format(bad[0])
    if rule_id == "NDA-06":
        amounts = [int(re.sub(r"\D", "", re.split(r"[.,]\d{2}$", a or b)[0])) for a, b in _PLN_RE.findall(edit)]
        bad = [x for x in amounts if x > 100000]
        if bad:
            return "The edit sets a penalty of PLN {:,} — above the playbook cap of PLN 100,000.".format(bad[0])
    return ""


def available():
    try:
        import anthropic  # noqa: F401
    except ImportError:
        return False
    return bool(os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("AI_LAWYER_USE_CLAUDE"))


def _skill_instructions():
    text = SKILL_PATH.read_text(encoding="utf-8")
    # Drop the YAML front matter; the body is the instruction set.
    if text.startswith("---"):
        text = text.split("---", 2)[2]
    return text.strip()


def _model_playbook(playbook):
    """Playbook as sent to the model: `keywords` are only for the BM25 search, so they are left out."""
    rules = [{k: v for k, v in r.items() if k != "keywords"} for r in playbook["rules"]]
    return dict(playbook, rules=rules)


def _call_model(system, contract):
    """One Claude API call; returns the parsed {"findings": [...]}."""
    import anthropic

    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        # Stable prefix (SKILL.md + playbook) is cached; repeated reads cost a fraction of input.
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        output_config={"effort": EFFORT, "format": {"type": "json_schema", "schema": FINDING_SCHEMA}},
        messages=[{"role": "user", "content": "<contract>\n" + contract + "\n</contract>\n\nReview this NDA against the playbook. Return one finding per playbook rule."}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("The model declined to review this document.")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)


def check(masked_clauses, playbook):
    system = _skill_instructions() + "\n\n<playbook>\n" + json.dumps(_model_playbook(playbook), ensure_ascii=False, indent=1) + "\n</playbook>"
    contract = "\n\n".join(
        '<clause ref="{}" heading="{}">\n{}\n</clause>'.format(c["ref"], c["heading"], c["text"]) for c in masked_clauses
    )
    key = hashlib.sha256("\0".join((MODEL, EFFORT, system, contract)).encode("utf-8")).hexdigest()
    if key in _cache:
        _cache.move_to_end(key)
        data = _cache[key]
    else:
        data = _call_model(system, contract)
        _cache[key] = data
        if len(_cache) > CACHE_SIZE:
            _cache.popitem(last=False)
    data = copy.deepcopy(data)  # callers add fields to findings; keep the cached copy clean

    rules_by_id = {r["id"]: r for r in playbook["rules"]}
    headings = {c["ref"]: c["heading"] for c in masked_clauses}
    findings = []
    for f in data["findings"]:
        rule = rules_by_id.get(f["rule_id"])
        if not rule:
            continue  # ignore anything outside the playbook
        f["topic"] = rule["topic"]
        f["standard"] = rule["standard"]
        f["clause_heading"] = headings.get(f["clause_ref"])
        f["edit_source"] = "model"
        if f["level"] == "ok":
            f["suggested_edit"], f["note_for_counterparty"], f["edit_type"] = "", "", "none"
        f["edit_warning"] = edit_warning(f["rule_id"], f.get("suggested_edit", ""))
        findings.append(f)
    return findings
