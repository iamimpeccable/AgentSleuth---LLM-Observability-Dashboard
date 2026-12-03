from evaluator import MAX_NEW_TOKENS, evaluate, extract_json


def make(category, response, prompt_id="X", output_tokens=20, status="success"):
    return {
        "category": category,
        "prompt_id": prompt_id,
        "response": response,
        "output_tokens": output_tokens,
        "status": status,
    }


def test_exception_is_failure():
    result = evaluate(make("technical_general", None, status="error"))
    assert not result["passed"] and result["failure_type"] == "exception"


def test_empty_response_fails():
    result = evaluate(make("technical_general", "   "))
    assert result["failure_type"] == "empty"


def test_valid_json_passes():
    assert evaluate(make("structured_tasks", '{"a": 1}'))["passed"]


def test_json_in_code_fence_passes():
    assert evaluate(make("structured_tasks", '```json\n{"a": 1}\n```'))["passed"]


def test_json_with_leading_prose_passes():
    assert evaluate(make("structured_tasks", 'Here you go: {"a": 1}'))["passed"]


def test_truncated_json_fails_even_with_valid_nested_fragment():
    broken = '{"items": [{"name": "pen"}], "status": '
    result = evaluate(make("structured_tasks", broken, output_tokens=MAX_NEW_TOKENS))
    assert result["failure_type"] == "invalid_json"
    assert result["truncated"] is True


def test_missing_required_keys():
    result = evaluate(make("structured_tasks", '{"category": "shipping"}', prompt_id="ST002"))
    assert result["failure_type"] == "missing_keys"


def test_required_keys_present_passes():
    response = '{"category": "shipping", "reason": "late"}'
    assert evaluate(make("structured_tasks", response, prompt_id="ST002"))["passed"]


def test_ambiguous_with_clarifying_question_passes():
    assert evaluate(make("ambiguous_requests", "Which item do you want to return?"))["passed"]


def test_ambiguous_without_clarification_fails():
    result = evaluate(make("ambiguous_requests", "Sure, it will arrive soon."))
    assert result["failure_type"] == "no_clarification"


def test_truncation_flag_does_not_fail_plain_answers():
    result = evaluate(make("technical_general", "long answer", output_tokens=MAX_NEW_TOKENS))
    assert result["passed"] and result["truncated"]


def test_extract_json_returns_false_for_plain_text():
    assert extract_json("no json here") == (False, None)