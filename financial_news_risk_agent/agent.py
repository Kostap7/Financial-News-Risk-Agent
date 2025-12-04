from __future__ import annotations

from typing import Dict, Any, List, Optional

from .llm_client import LLMClient
from .news_tools import fetch_latest_news
from .analysis_tools import analyze_article_risk


class FinancialNewsRiskAgent:
    """Agent that uses tools to fetch news, analyze risk, and aggregate results."""

    def __init__(self, llm: LLMClient):
        self.llm = llm

    def run(self, ticker: Optional[str], query: Optional[str], limit: int = 10) -> Dict[str, Any]:
        """Execute full agentic pipeline and return structured result."""
        planning_summary = self._planning_stage(ticker, query, limit)
        articles = fetch_latest_news(ticker=ticker, query=query, limit=limit)

        annotated_articles: List[Dict[str, Any]] = []
        for a in articles:
            risk_info = analyze_article_risk(a, self.llm)
            annotated_articles.append({**a, **risk_info})

        overall = self._aggregate_stage(ticker, query, annotated_articles, planning_summary)

        return {
            "meta": {"ticker": ticker, "query": query, "limit": limit},
            "articles": annotated_articles,
            "overall": overall,
        }

    def _planning_stage(self, ticker: Optional[str], query: Optional[str], limit: int) -> str:
        target = ticker or query
        system = "You are a financial risk agent planning your analysis steps."
        user = f"""Target: {target}
Limit: {limit} articles.

Briefly outline (1-3 sentences) what kinds of risks you will pay attention to in the news (regulatory, credit, etc.)."""
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        plan = self.llm.chat(messages)
        return plan.strip()

    def _aggregate_stage(
        self,
        ticker: Optional[str],
        query: Optional[str],
        annotated_articles: List[Dict[str, Any]],
        planning_summary: str,
    ) -> Dict[str, Any]:
        target = ticker or query

        simplified_articles = []
        for a in annotated_articles:
            simplified_articles.append(
                {
                    "title": a.get("title"),
                    "source": a.get("source"),
                    "published_at": a.get("published_at"),
                    "sentiment": a.get("sentiment"),
                    "risk_tags": a.get("risk_tags"),
                    "risk_score": a.get("risk_score"),
                }
            )

        system_prompt = (
            "You are a senior financial risk officer. "
            "You receive a set of news articles with pre-computed risk scores and tags, "
            "and you must produce an overall risk assessment for the asset. "
            "Use a 0-100 overall risk_score and label it LOW, MODERATE, or HIGH. "
            "Mention which risk tags dominate. Do NOT give investment advice."
        )

        user_prompt = f"""Target: {target}

Planning summary:
{planning_summary}

Article-level risk data (JSON-like):
{simplified_articles}

Return a JSON object with:
- overall_risk_score: integer 0-100
- risk_label: one of ["LOW", "MODERATE", "HIGH"]
- key_drivers: list of short bullet strings describing main risk drivers
- short_summary: 2-4 sentences summarizing the situation
"""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        result = self.llm.chat_json(messages)

        return {
            "overall_risk_score": int(result.get("overall_risk_score", 0)),
            "risk_label": result.get("risk_label", "UNKNOWN"),
            "key_drivers": result.get("key_drivers", []),
            "short_summary": result.get("short_summary", ""),
        }
