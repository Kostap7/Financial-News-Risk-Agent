import typer
from financial_news_risk_agent.pipeline import run_financial_news_risk_analysis

app = typer.Typer(help="Financial News Risk Agent - auto news sentiment & risk labeling")


@app.command()
def analyze(
    ticker: str = typer.Option(None, "--ticker", "-t", help="Ticker symbol, e.g. TSLA."),
    query: str = typer.Option(None, "--query", "-q", help="Free-text company or topic query, e.g. 'NVIDIA'."),
    limit: int = typer.Option(10, "--limit", "-n", help="Maximum number of articles to analyze."),
    save_report: bool = typer.Option(False, "--save-report/--no-save-report", help="Save report to a Markdown file."),
    output_dir: str = typer.Option("outputs", "--out", "-o", help="Output directory for saved reports."),
):
    """Run the agent on recent financial news for a ticker or query."""
    if not ticker and not query:
        raise typer.BadParameter("You must provide either --ticker or --query.")
    run_financial_news_risk_analysis(
        ticker=ticker,
        query=query,
        limit=limit,
        save_report=save_report,
        output_dir=output_dir,
    )


if __name__ == "__main__":
    app()
