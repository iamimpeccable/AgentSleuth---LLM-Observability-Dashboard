
# cost_calculator.py

from decimal import Decimal, ROUND_HALF_UP

from cost_config import (
    LOCAL_POWER_WATTS,
    ELECTRICITY_RATE_PER_KWH,
    API_INPUT_PRICE_PER_MILLION,
    API_OUTPUT_PRICE_PER_MILLION,
)


def calculate_local_compute_cost(latency_seconds):
    """
    Estimate electricity cost for one local inference request.

    Formula:
        (Watts * Seconds / 3,600,000) * Electricity rate
    """
    if latency_seconds is None:
        return None

    energy_kwh = (
        Decimal(str(LOCAL_POWER_WATTS))
        * Decimal(str(latency_seconds))
        / Decimal("3600000")
    )

    cost = energy_kwh * Decimal(str(ELECTRICITY_RATE_PER_KWH))

    return cost.quantize(Decimal("0.00000001"), rounding=ROUND_HALF_UP)


def calculate_api_equivalent_cost(input_tokens, output_tokens):
    """
    Calculate hypothetical API cost using configured token rates.

    No API request is made.

    Formula:
        (Input tokens * input price + output tokens * output price)
        / 1,000,000
    """
    if input_tokens is None or output_tokens is None:
        return None

    input_cost = (
        Decimal(str(input_tokens))
        * Decimal(str(API_INPUT_PRICE_PER_MILLION))
    )

    output_cost = (
        Decimal(str(output_tokens))
        * Decimal(str(API_OUTPUT_PRICE_PER_MILLION))
    )

    total_cost = (input_cost + output_cost) / Decimal("1000000")

    return total_cost.quantize(
        Decimal("0.00000001"),
        rounding=ROUND_HALF_UP,
    )


def calculate_costs(record):
    """
    Calculate both cost estimates for a telemetry record.
    """
    return {
        "local_compute_cost": calculate_local_compute_cost(
            record.get("latency_seconds")
        ),
        "api_equivalent_cost": calculate_api_equivalent_cost(
            record.get("input_tokens"),
            record.get("output_tokens"),
        ),
    }
