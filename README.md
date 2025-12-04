# Financial News Risk Agent

A complete agentic workflow that:
- Fetches live news using the NewsAPI
- Runs LLM-based sentiment, risk scoring, and summary generation
- Produces structured, professional risk reports in JSON or Markdown
- Demonstrates tool usage, multi-step LLM reasoning, and automation patterns

## Project Structure
```
financial_news_risk_agent/
│
├── agent/                # Agent logic, tool orchestration
├── news_tools/           # News API client + retrieval logic
├── analysis_tools/       # Sentiment, risk scoring, classification
├── reporting/            # Markdown + JSON report builders
├── pipeline/             # High-level pipeline runner
├── cli.py                # Command line interface wrapper
├── examples/             # Example outputs and demo commands
├── outputs/              # Auto-generated reports
└── README.md
```

## Features
- Real agentic workflow with deterministic steps
- Clean separation of concerns
- Supports OpenAI models and vLLM local inference
- CLI interface for automated batch runs
- Professional-quality reports for interview evaluation

## Setup
1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# .venv\Scripts\activate  # Windows PowerShell
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set environment variables:
```bash
export OPENAI_API_KEY="sk-..."      # for the LLM agent
export NEWSAPI_KEY="your_newsapi_key_here"
```

## Run Example
```
python cli.py analyze --query "NVIDIA" --limit 5 --save-report --out outputs
```

The agent will:

Stage 1. Plan what to look for.
Stage 2. Fetch recent news with `fetch_latest_news`.
Stage 3. Analyze each article with `analyze_article_risk`.
Stage 4. Aggregate into an overall risk score & report.