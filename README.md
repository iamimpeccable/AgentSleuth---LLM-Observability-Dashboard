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
- Local compute cost:	Estimated electricity cost based on configured power consumption and runtime
- API-equivalent cost:	Hypothetical cost using configured API token pricing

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

### Prerequisites

Before running AgentSleuth, make sure you have:

- Python 3.10 or later
- PostgreSQL installed and running
- Git
- Sufficient memory and disk space to download and run Qwen2.5-1.5B-Instruct locally

### 1. Clone the repository

```bash
git clone https://github.com/iamimpeccable/AgentSleuth---LLM-Observability-Dashboard.git

cd AgentSleuth---LLM-Observability-Dashboard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

AgentSleuth uses PostgreSQL to persist inference telemetry, evaluation results, and cost estimates.

**Create the database**

Open pgAdmin or your PostgreSQL terminal and create a database named:

```sql
CREATE DATABASE llm_observability;
```

**Initialize the database schema**

Connect to the newly created `llm_observability` database and execute the contents of:

```text
schema.sql
```

If you are setting up a fresh database, use the complete schema rather than running historical migrations separately. The migration scripts are intended for databases created using earlier versions of AgentSleuth.

**Configure database credentials**

Create a `.env` file in the project root directory:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=llm_observability
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Replace `your_postgresql_password` with your PostgreSQL password.

Keep `.env` private. It is excluded from version control through `.gitignore`. Never commit database credentials.

### 5. Run AgentSleuth

Once PostgreSQL is running and configured:

```bash
python app.py
```

The application loads the local Qwen2.5-1.5B-Instruct model, processes the categorized prompt suite, captures telemetry, evaluates responses, estimates costs, and saves the resulting records to PostgreSQL.

The model is downloaded through Hugging Face when required. Initial execution may take longer because of model downloads and initialization.

### 6. Run automated tests

## Testing

AgentSleuth uses pytest to validate its telemetry and response evaluation
components.

Run the test suite:

```bash
pytest
```
This runs the project's automated tests for telemetry and response evaluation.

### 7. Explore the analytics

Connect Power BI Desktop to the PostgreSQL database:

- Server: `localhost:5432`
- Database: `llm_observability`
- Schema: `public`

Load the `llm_requests` table and `category_summary` view to explore request-level telemetry and category-level analytics.

**Note:** Power BI Desktop is a separate application and must be installed independently.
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
