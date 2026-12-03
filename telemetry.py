import time
import uuid

MAX_NEW_TOKENS = 100


def run_with_telemetry(generator, prompt, max_new_tokens=MAX_NEW_TOKENS):
    request_id = str(uuid.uuid4())
    messages = [{"role": "user", "content": prompt}]
    start_time = time.perf_counter()

    try:
        # Greedy decoding keeps runs reproducible, which matters for evals.
        result = generator(
            messages,
            max_new_tokens=max_new_tokens,
            do_sample=False,
        )
        latency_seconds = time.perf_counter() - start_time

        # With chat-style input, generated_text is the message list;
        # the last message is the assistant's reply.
        response = result[0]["generated_text"][-1]["content"]

        tokenizer = generator.tokenizer
        # Count what the model actually received (chat template included).
        prompt_text = tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        input_tokens = len(tokenizer.encode(prompt_text))
        # Count only the generated text, not the prompt.
        output_tokens = len(tokenizer.encode(response, add_special_tokens=False))

        return {
            "request_id": request_id,
            "prompt": prompt,
            "response": response,
            "latency_seconds": round(latency_seconds, 2),
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "status": "success",
            "error_message": None,
        }

    except Exception as error:
        latency_seconds = time.perf_counter() - start_time
        return {
            "request_id": request_id,
            "prompt": prompt,
            "response": None,
            "latency_seconds": round(latency_seconds, 2),
            "input_tokens": None,
            "output_tokens": None,
            "status": "error",
            "error_message": str(error),
        }