from __future__ import annotations

from typing import Dict, Any

from .llm_client import LLMClient


def analyze_article_risk(article: Dict[str, Any], llm: LLMClient) -> Dict[str, Any]:
    """Use the LLM to classify sentiment & risk tags for a single article."""
    title = article.get("title") or ""
    desc = article.get("description") or ""

    system_prompt = (
        "You are a financial risk analyst. "
        "Given a news article headline and description, you: "
        "(1) determine sentiment, "
        "(2) identify risk tags, and "
        "(3) assign a 0-100 risk score (0=no concern, 100=very severe concern). "
        "Focus on regulatory, litigation, credit, liquidity, governance, market volatility, and macro risks."
    )

    user_prompt = f"""Headline: {title}
Description: {desc}

Return a JSON object with:
- sentiment: one of ["very_negative", "negative", "neutral", "positive", "very_positive"]
- risk_tags: list of short lowercase tags
- risk_score: integer 0-100
- rationale: 1-3 sentence explanation
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    result = llm.chat_json(messages)

    sentiment = result.get("sentiment", "neutral")
    risk_tags = result.get("risk_tags", [])
    risk_score = int(result.get("risk_score", 0))
    rationale = result.get("rationale", "").strip()

    return {
        "sentiment": sentiment,
        "risk_tags": risk_tags,
        "risk_score": risk_score,
        "rationale": rationale,
    }
