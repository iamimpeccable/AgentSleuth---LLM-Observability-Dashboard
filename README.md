# AgentSleuth — LLM Observability & Reliability Platform

**Monitor. Evaluate. Understand. Improve.**

AgentSleuth is a Python-based LLM observability and evaluation platform designed to monitor inference performance, evaluate model responses, identify reliability issues, and estimate inference costs.

It currently integrates a locally hosted Qwen model with a telemetry pipeline and PostgreSQL database, with Power BI providing analytical reporting.

## Project Overview

LLM applications need more than successful response generation. They need visibility into latency, token consumption, response quality, failures, and operating costs.

AgentSleuth explores how these concerns can be measured and analyzed through a reproducible prompt-testing pipeline.

The project uses a locally hosted model to avoid requiring paid inference API calls during experimentation.

## Architecture

```text
                 Categorized Prompt Suite
                           |
                           v
                     Python Backend
                           |
                           v
                    Local Qwen Model
                           |
                           v
                    Telemetry Capture
                           |
                           v
                   Response Evaluation
                           |
                           v
                     Cost Estimation
                           |
                           v
                       PostgreSQL
                           |
                           v
                       Power BI
```

## Key Features

### 1. LLM Inference and Telemetry
- Integrates Qwen2.5-1.5B-Instruct using Hugging Face Transformers.
- Captures inference latency using Python's high-resolution performance timer.
- Tracks input and output token counts.
- Records request identifiers, model information, status, and errors.

### 2. Automated Response Evaluation
- Detects inference exceptions and empty responses.
- Validates expected JSON structures for structured tasks.
- Checks clarification behavior for ambiguous requests.
- Flags potentially truncated responses based on output-token limits.
- Records evaluation outcomes and failure categories.

*Current evaluation uses deterministic heuristics. It is not yet a comprehensive semantic or factual correctness evaluator.*

### 3. Cost Estimation
- Estimates local inference electricity cost using runtime, configured power consumption, and electricity price.
- Calculates hypothetical API-equivalent costs using configurable input and output token pricing.
- Keeps local compute estimates separate from hypothetical API costs.

### 4. PostgreSQL Persistence
- Stores request-level telemetry and evaluation results.
- Maintains structured records for analysis.
- Uses SQL views to aggregate metrics by prompt category.

### 5. Power BI Analytics
- Tracks request volume, latency, and token usage.
- Analyzes evaluation outcomes and potential truncation.
- Compares estimated local compute and API-equivalent costs.
- Supports category-level analysis.

## Initial Experiment

The initial test suite contains 30 categorized prompts evaluated against a locally hosted Qwen model.

| Metric | Initial result |
|---|---:|
| Total requests | 30 |
| Passed current evaluation checks | 30 |
| Failed current evaluation checks | 0 |
| Potentially truncated responses | 21 |
| Non-truncated responses | 9 |

These results demonstrate the current evaluator's behavior, not independently verified response correctness.

## Technology Stack

- **Language:** Python
- **LLM:** Qwen2.5-1.5B-Instruct
- **Model integration:** Hugging Face Transformers
- **Database:** PostgreSQL
- **Analytics:** Power BI
- **Testing:** pytest
- **Data processing:** Python, SQL

## Running Locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Configure PostgreSQL credentials using a local `.env` file.
5. Create the database and execute the SQL schema.
6. Run the application:

```bash
python app.py
```

Run the automated tests with:

```bash
pytest
```

The model is downloaded through Hugging Face when required. Local execution performance depends on available hardware.

## Current Development

AgentSleuth is actively evolving.

Planned improvements include:

- More comprehensive response-quality evaluation.
- Relevance and completeness measurements.
- Improved failure classification and evaluation reporting.
- An interactive chat interface for querying the local model.
- Tool-using agent workflows and external API integrations.
- Expanded performance and reliability experiments.

## Motivation

The goal of AgentSleuth is to explore an important aspect of applied AI engineering: building LLM applications that can be measured, evaluated, debugged, and improved rather than simply generating responses.
