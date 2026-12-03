
# cost_config.py

"""
Configuration for AgentSleuth cost estimation.

Local compute cost:
    Estimated electricity cost of running local inference.

API-equivalent cost:
    Hypothetical cost of processing the same tokens
    through a paid inference API. No API calls are made.
"""

# ----------------------------------
# 1. Local compute cost configuration
# ----------------------------------

# Estimated average CPU power consumption in watts.
# Placeholder assumption: replace with measured/estimated usage.
LOCAL_POWER_WATTS = 65.0

# Example electricity rate in USD per kWh.
# Replace with your actual electricity rate.
ELECTRICITY_RATE_PER_KWH = 0.15


# ----------------------------------
# 2. API-equivalent pricing
# ----------------------------------

# Example placeholder rates in USD per 1 million tokens.
# These are NOT verified provider prices.
# They are configurable benchmark assumptions.

API_PROVIDER_NAME = "Example Benchmark"

API_MODEL_NAME = "Example Model"

API_INPUT_PRICE_PER_MILLION = 0.50

API_OUTPUT_PRICE_PER_MILLION = 1.50


# ----------------------------------
# 3. Currency configuration
# ----------------------------------

CURRENCY = "USD"
