import logging
from collections import Counter

from transformers import pipeline

from database import save_record
from evaluator import evaluate_record
from prompts import all_prompts
from telemetry import MAX_NEW_TOKENS, run_with_telemetry
from cost_calculator import calculate_costs

MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("agentsleuth")


def main():
    generator = pipeline("text-generation", model=MODEL_NAME)
    records = []

    for item in all_prompts:
        record = run_with_telemetry(generator, item["prompt"], MAX_NEW_TOKENS)
        record["prompt_id"] = item["prompt_id"]
        record["category"] = item["category"]
        record["model_name"] = MODEL_NAME
        evaluate_record(record, MAX_NEW_TOKENS)

    # Calculate local compute and API-equivalent costs.
        record.update(calculate_costs(record))
        records.append(record)

        try:
            save_record(record)
        except Exception:
            logger.exception("Database save failed for %s", record["prompt_id"])

        logger.info(
            "%s (%s) status=%s passed=%s failure=%s truncated=%s latency=%ss out_tokens=%s",
            record["prompt_id"], record["category"], record["status"],
            record["passed"], record["failure_type"], record["truncated"],
            record["latency_seconds"], record["output_tokens"],
        )

    failures = Counter(r["failure_type"] for r in records if not r["passed"])
    logger.info("Total: %d | Passed: %d | Failures by type: %s",
                len(records), sum(r["passed"] for r in records), dict(failures))


if __name__ == "__main__":
    main()