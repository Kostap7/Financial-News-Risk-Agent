from __future__ import annotations

from pathlib import Path
from typing import Optional

from .llm_client import LLMClient
from .agent import FinancialNewsRiskAgent
from .reporting import format_risk_report


def run_financial_news_risk_analysis(
    ticker: Optional[str],
    query: Optional[str],
    limit: int = 10,
    save_report: bool = False,
    output_dir: str = "outputs",
) -> None:
    llm = LLMClient()
    agent = FinancialNewsRiskAgent(llm)

    result = agent.run(ticker=ticker, query=query, limit=limit)

    report_text = format_risk_report(result)
    print(report_text)

    if save_report:
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        target = ticker or query or "unknown_target"
        safe_target = "".join(c if c.isalnum() else "_" for c in target)
        out_path = out_dir / f"news_risk_report_{safe_target}.md"
        out_path.write_text(report_text, encoding="utf-8")
        print(f"\nReport saved to: {out_path}")
