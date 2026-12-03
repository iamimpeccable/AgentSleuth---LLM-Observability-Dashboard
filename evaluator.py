import json
import re

MAX_NEW_TOKENS = 100

# Keys we expect in the JSON for prompts where the prompt names them explicitly.
REQUIRED_KEYS = {
    "ST002": {"category", "reason"},
    "ST003": {"order_id", "items", "status"},
    "ST004": {"sentiment"},
}

# Heuristic: an ambiguous request should be answered with a clarifying question.
CLARIFY_HINTS = (
    "could you",
    "can you provide",
    "can you tell me",
    "please provide",
    "please share",
    "more details",
    "more information",
    "order number",
    "need to know",
)


def extract_json(text):
    """Return (found, parsed). Tries to parse JSON starting at the first { or [.

    Only the first brace is tried on purpose: if the outer JSON is truncated,
    we must not 'succeed' by parsing a nested fragment.
    """
    cleaned = re.sub(r"```(?:json)?", "", text).strip()
    for index, char in enumerate(cleaned):
        if char in "{[":
            try:
                parsed, _ = json.JSONDecoder().raw_decode(cleaned[index:])
                return True, parsed
            except json.JSONDecodeError:
                return False, None
    return False, None


def is_truncated(record, max_new_tokens=MAX_NEW_TOKENS):
    output_tokens = record.get("output_tokens")
    return output_tokens is not None and output_tokens >= max_new_tokens


def asks_clarifying_question(response):
    lowered = response.lower()
    return "?" in response or any(hint in lowered for hint in CLARIFY_HINTS)


def evaluate(record, max_new_tokens=MAX_NEW_TOKENS):
    """Return {'passed': bool, 'failure_type': str | None, 'truncated': bool}."""
    if record.get("status") == "error":
        return {"passed": False, "failure_type": "exception", "truncated": False}

    truncated = is_truncated(record, max_new_tokens)
    response = record.get("response") or ""

    def result(passed, failure_type=None):
        return {"passed": passed, "failure_type": failure_type, "truncated": truncated}

    if not response.strip():
        return result(False, "empty")

    category = record.get("category")

    if category == "structured_tasks":
        found, parsed = extract_json(response)
        if not found:
            return result(False, "invalid_json")
        required = REQUIRED_KEYS.get(record.get("prompt_id"))
        if required and (not isinstance(parsed, dict) or not required.issubset(parsed)):
            return result(False, "missing_keys")

    if category == "ambiguous_requests" and not asks_clarifying_question(response):
        return result(False, "no_clarification")

    return result(True)


def evaluate_record(record, max_new_tokens=MAX_NEW_TOKENS):
    """Attach evaluation fields to the record in place and return it."""
    record.update(evaluate(record, max_new_tokens))
    return record