from __future__ import annotations

import os
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

import requests

from .config import DEFAULT_NEWS_DAYS


def fetch_latest_news(
    ticker: Optional[str] = None,
    query: Optional[str] = None,
    limit: int = 10,
) -> List[Dict[str, Any]]:
    """Fetch recent news articles using NewsAPI."""
    api_key = os.getenv("NEWSAPI_KEY")
    if not api_key:
        raise RuntimeError("NEWSAPI_KEY environment variable is not set.")

    if not ticker and not query:
        raise ValueError("fetch_latest_news requires either ticker or query.")

    q = ticker if ticker else query

    to_date = datetime.utcnow()
    from_date = to_date - timedelta(days=DEFAULT_NEWS_DAYS)

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": q,
        "from": from_date.strftime("%Y-%m-%d"),
        "to": to_date.strftime("%Y-%m-%d"),
        "sortBy": "publishedAt",
        "language": "en",
        "pageSize": limit,
        "apiKey": api_key,
    }

    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    articles_raw = data.get("articles", [])
    articles: List[Dict[str, Any]] = []
    for a in articles_raw[:limit]:
        articles.append(
            {
                "title": a.get("title"),
                "description": a.get("description"),
                "url": a.get("url"),
                "source": (a.get("source") or {}).get("name"),
                "published_at": a.get("publishedAt"),
            }
        )
    return articles
