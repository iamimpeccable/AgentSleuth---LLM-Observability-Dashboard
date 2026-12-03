from telemetry import run_with_telemetry


class FakeTokenizer:
    def apply_chat_template(self, messages, tokenize=False, add_generation_prompt=True):
        return "user: " + messages[0]["content"]

    def encode(self, text, add_special_tokens=True):
        return text.split()


class FakeGenerator:
    tokenizer = FakeTokenizer()

    def __call__(self, messages, **kwargs):
        reply = {"role": "assistant", "content": "hello world foo"}
        return [{"generated_text": [messages[0], reply]}]


class FailingGenerator:
    tokenizer = FakeTokenizer()

    def __call__(self, messages, **kwargs):
        raise RuntimeError("boom")


def test_success_record_fields():
    record = run_with_telemetry(FakeGenerator(), "What is an LLM?")
    assert record["status"] == "success"
    assert record["response"] == "hello world foo"
    assert record["error_message"] is None
    assert record["latency_seconds"] >= 0


def test_token_counts_separate_prompt_and_response():
    record = run_with_telemetry(FakeGenerator(), "What is an LLM?")
    assert record["input_tokens"] == 5   # "user: What is an LLM?"
    assert record["output_tokens"] == 3  # only the generated text


def test_error_is_captured_not_raised():
    record = run_with_telemetry(FailingGenerator(), "anything")
    assert record["status"] == "error"
    assert record["error_message"] == "boom"
    assert record["response"] is None
    assert record["input_tokens"] is None


def test_each_request_gets_unique_id():
    a = run_with_telemetry(FakeGenerator(), "x")
    b = run_with_telemetry(FakeGenerator(), "x")
    assert a["request_id"] != b["request_id"]