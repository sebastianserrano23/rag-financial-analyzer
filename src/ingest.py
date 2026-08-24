"""
ingest.py — Pull 10-K filings from SEC EDGAR into the local corpus.

Reads data/filings_manifest.csv (the committed list of what to fetch) and
downloads each 10-K into data/corpus/<TICKER>/. The corpus itself is
git-ignored: this script + the manifest are the reproducible recipe that
rebuilds it on any machine.

SEC requires a descriptive User-Agent with contact info on every request,
and rate-limits to <10 requests/sec. This script uses sec-edgar-downloader,
which handles the EDGAR endpoints, but you MUST set a real contact string.

Usage:
    python src/ingest.py --email "you@example.com"
    python src/ingest.py --email "you@example.com" --manifest data/filings_manifest.csv

Install:
    pip install sec-edgar-downloader
"""

import argparse
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = REPO_ROOT / "data" / "filings_manifest.csv"
CORPUS_DIR = REPO_ROOT / "data" / "corpus"


def load_manifest(manifest_path: Path):
    """Read the manifest CSV into a list of dict rows."""
    if not manifest_path.exists():
        sys.exit(f"[ingest] Manifest not found: {manifest_path}")
    with open(manifest_path, newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit(f"[ingest] Manifest is empty: {manifest_path}")
    required = {
        "ticker",
        "company",
        "cik",
        "fiscal_year",
        "form_type",
        "fy_end_month",
        "fy_end_day",
    }
    missing = required - set(rows[0].keys())
    if missing:
        sys.exit(f"[ingest] Manifest missing columns: {missing}")
    return rows


def filing_date_window(fiscal_year: str, fy_end_month: str, fy_end_day: str):
    """
    Return (after, before) filing-date bounds that isolate the 10-K for the
    given fiscal year, regardless of how much time has passed since.

    "Most recent 10-K" drifts as fiscal years roll over, so we instead bound
    by filing date: after = fiscal year-end, before = fiscal year-end + 200
    days. Filers report within ~60-90 days of year-end, so 200 days is a
    comfortable margin that still lands well before the *next* year's filing
    (~365 days later).
    """
    period_end = date(int(fiscal_year), int(fy_end_month), int(fy_end_day))
    return period_end, period_end + timedelta(days=200)


def download_filings(rows, email: str):
    """
    Download one 10-K per manifest row, bounded to the filing-date window
    that corresponds to each row's target fiscal year (see
    filing_date_window). This avoids silently pulling the wrong fiscal
    year's filing once "most recent" has rolled past the target year.
    """
    try:
        from sec_edgar_downloader import Downloader # type: ignore # pylance 
    except ImportError:
        sys.exit(
            "[ingest] sec-edgar-downloader not installed.\n"
            "         Run: pip install sec-edgar-downloader"
        )

    CORPUS_DIR.mkdir(parents=True, exist_ok=True)

    # Downloader writes into <download_folder>/sec-edgar-filings/<TICKER>/10-K/...
    # We point it at the corpus dir and pass a company name + contact email,
    # which becomes the required SEC User-Agent header.
    dl = Downloader("RAG-Financial-Analyzer", email, str(CORPUS_DIR))

    results = []
    for row in rows:
        ticker = row["ticker"].strip()
        form = row["form_type"].strip()
        fy = row["fiscal_year"].strip()
        after, before = filing_date_window(
            fy, row["fy_end_month"].strip(), row["fy_end_day"].strip()
        )
        print(
            f"[ingest] {ticker} {form} (target FY{fy}) — requesting filings "
            f"between {after} and {before}..."
        )
        try:
            # Filing-date bounded, not "most recent" — see filing_date_window.
            # download_details=True also saves the human-readable primary
            # document alongside the full submission.
            n = dl.get(
                form,
                ticker,
                limit=1,
                after=after.isoformat(),
                before=before.isoformat(),
                download_details=True,
            )
            print(f"[ingest]   downloaded {n} filing(s) for {ticker}")
            results.append((ticker, fy, n))
        except Exception as e:  # noqa: BLE001 — surface any EDGAR/network error per-ticker
            print(f"[ingest]   ERROR for {ticker}: {e}", file=sys.stderr)
            results.append((ticker, fy, 0))

    return results


def summarize(results):
    print("\n[ingest] Summary")
    print("[ingest] --------")
    ok = 0
    for ticker, fy, n in results:
        status = "ok" if n else "FAILED"
        if n:
            ok += 1
        print(f"[ingest]   {ticker:6s} FY{fy}  {status}")
    print(f"[ingest] {ok}/{len(results)} tickers downloaded.")
    print(f"[ingest] Corpus root: {CORPUS_DIR}")
    print("[ingest] NOTE: verify each filing is the fiscal year you want before labeling.")


def main():
    ap = argparse.ArgumentParser(description="Pull 10-K filings from SEC EDGAR.")
    ap.add_argument(
        "--email",
        required=True,
        help="Contact email for the SEC User-Agent header (required by SEC).",
    )
    ap.add_argument(
        "--manifest",
        default=str(DEFAULT_MANIFEST),
        help="Path to the filings manifest CSV.",
    )
    args = ap.parse_args()

    rows = load_manifest(Path(args.manifest))
    print(f"[ingest] Loaded {len(rows)} filings from manifest.")
    results = download_filings(rows, args.email)
    summarize(results)


if __name__ == "__main__":
    main()
