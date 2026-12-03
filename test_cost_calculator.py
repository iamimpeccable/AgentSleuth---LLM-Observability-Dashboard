
from cost_calculator import calculate_costs

sample_record = {
    "latency_seconds": 20,
    "input_tokens": 100,
    "output_tokens": 200,
}

costs = calculate_costs(sample_record)

print("Local compute cost:", costs["local_compute_cost"])
print("API-equivalent cost:", costs["api_equivalent_cost"])
