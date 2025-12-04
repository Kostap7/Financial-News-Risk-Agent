from __future__ import annotations

from typing import Dict, Any, List


def format_risk_report(result: Dict[str, Any]) -> str:
    meta = result.get("meta", {})
    overall = result.get("overall", {})
    articles: List[Dict[str, Any]] = result.get("articles", [])

    target = meta.get("ticker") or meta.get("query") or "(unknown target)"
    limit = meta.get("limit", len(articles))

    lines: List[str] = []

    lines.append("=== Financial News Risk Report ===")
    lines.append(f"Target: {target}")
    lines.append(f"Articles analyzed: {len(articles)} (requested limit={limit})")
    lines.append("")

    lines.append("--- Overall Assessment ---")
    lines.append(f"Overall risk score: {overall.get('overall_risk_score', 0)} / 100")
    lines.append(f"Risk label: {overall.get('risk_label', 'UNKNOWN')}")
    lines.append("")

    key_drivers = overall.get("key_drivers", [])
    if key_drivers:
        lines.append("Key drivers:")
        for d in key_drivers:
            lines.append(f"- {d}")
        lines.append("")

    summary = overall.get("short_summary", "")
    if summary:
        lines.append("Summary:")
        lines.append(summary)
        lines.append("")

    lines.append("--- Per-Article Breakdown ---")
    for idx, a in enumerate(articles, start=1):
        title = a.get("title") or "(no title)"
        source = a.get("source") or "unknown source"
        published_at = a.get("published_at") or "unknown date"
        sentiment = a.get("sentiment") or "neutral"
        risk_tags = a.get("risk_tags") or []
        risk_score = a.get("risk_score", 0)
        rationale = a.get("rationale") or ""

        tag_str = ", ".join(risk_tags) if risk_tags else "(no tags)"

        lines.append(f"{idx}. [{sentiment.upper()} | risk={risk_score}/100 | tags={tag_str}]")
        lines.append(f"   Source: {source} | Published: {published_at}")
        lines.append(f"   Title: {title}")
        if rationale:
            lines.append(f"   Rationale: {rationale}")
        if a.get("url"):
            lines.append(f"   URL: {a['url']}")
        lines.append("")

    return "\n".join(lines)
