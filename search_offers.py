"""search_offers.py - job offer search helper (offer-search skill contract).

Providers implemented: serper only (Google SERP, no jobs endpoint).
Keys come from .env (SERPER_API_KEY); keys are never printed.

Exit codes:
  0 success
  2 auth error (401/403 or missing key)
  3 quota error (429)
  4 network/HTTP error
  5 usage error

Usage:
  uv run search_offers.py --check
  uv run search_offers.py --provider serper --query "site:justjoin.it data engineer <city>" --days 14 --limit 20 --out searches/<run>/raw/serper-1.json
  uv run search_offers.py --normalize "searches/<run>/raw/*.json" --out searches/<run>/results.json
"""

from __future__ import annotations

import argparse
import glob as globmod
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

SERPER_URL = "https://google.serper.dev/search"

# Boards reachable via site: queries. LinkedIn deliberately excluded (user request).
BOARDS = {
    "justjoin.it": "JustJoin.it",
    "nofluffjobs.com": "NoFluffJobs",
    "pracuj.pl": "Pracuj.pl",
    "theprotocol.it": "TheProtocol",
    "remoteok.com": "RemoteOK",
    "weworkremotely.com": "WeWorkRemotely",
    "remotive.com": "Remotive",
}

# Serper has no exact date-window parameter; approximate with Google's qdr buckets.
QDR_BUCKETS = ((7, "qdr:w"), (31, "qdr:m"), (365, "qdr:y"))


def die(code: int, reason: str) -> "NoReturn":  # type: ignore[valid-type]
    print(f"error: {reason}", file=sys.stderr)
    sys.exit(code)


def load_env() -> None:
    """Minimal .env loader; does not override existing environment values."""
    for base in (Path.cwd(), Path(__file__).resolve().parent):
        env_file = base / ".env"
        if not env_file.is_file():
            continue
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key, value = key.strip(), value.strip().strip("'\"")
            if key and key not in os.environ:
                os.environ[key] = value
        return


def qdr_for_days(days: int | None) -> str | None:
    if not days or days <= 0:
        return None
    for threshold, tbs in QDR_BUCKETS:
        if days <= threshold:
            return tbs
    return None


def serper_search(query: str, limit: int, days: int | None) -> dict:
    key = os.environ.get("SERPER_API_KEY")
    if not key:
        die(2, "SERPER_API_KEY missing - check .env")
    payload: dict = {"q": query, "num": max(1, min(limit, 100))}
    tbs = qdr_for_days(days)
    if tbs:
        payload["tbs"] = tbs
    request = urllib.request.Request(
        SERPER_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"X-API-KEY": key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:200]
        if exc.code in (401, 403):
            die(2, f"serper {exc.code}: bad or missing key - check SERPER_API_KEY in .env")
        if exc.code == 429:
            die(3, "serper 429: quota/credits exhausted - stop and report")
        die(4, f"serper HTTP {exc.code}: {body}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        die(4, f"network error contacting serper: {exc}")


def clean_title(title: str, url: str) -> str:
    """Strip a trailing board-name suffix from SERP titles, e.g. 'Job | JustJoin.it'."""
    domain = urlparse(url).netloc.removeprefix("www.")
    board = BOARDS.get(domain, "")
    for sep in (" | ", " – ", " — ", " - "):
        parts = title.split(sep)
        if len(parts) > 1 and board and board.lower() in parts[-1].lower():
            title = sep.join(parts[:-1])
    return title.strip()


def run_search(args: argparse.Namespace) -> int:
    data = serper_search(args.query, args.limit, args.days)
    organic = data.get("organic", [])
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"saved {len(organic)} serper results -> {out}")
    return 0


def normalize_record(item: dict, retrieved_at: str) -> dict:
    url = item.get("link") or ""
    return {
        "id": hashlib.sha1(f"serper|{url}".encode("utf-8")).hexdigest()[:16],
        "title": clean_title(item.get("title") or "", url),
        "company": None,
        "location": None,
        "remote": None,
        "employment_type": None,
        "salary_text": None,
        "posted_at": item.get("date") or None,
        "provider": "serper",
        "apply_url": url,
        "snippet": item.get("snippet") or None,
        "description_full": False,
        "retrieved_at": retrieved_at,
    }


def run_normalize(args: argparse.Namespace) -> int:
    seen: set[str] = set()
    records: list[dict] = []
    raw_files: list[str] = []
    for pattern in args.inputs:
        matches = sorted(globmod.glob(pattern))
        if not matches:
            die(5, f"no files match: {pattern}")
        raw_files.extend(matches)
    for path in raw_files:
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            die(5, f"cannot read raw file {path}: {exc}")
        if not isinstance(data, dict) or "organic" not in data:
            die(5, f"{path} is not a serper raw result (missing 'organic')")
        retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        for item in data.get("organic", []):
            record = normalize_record(item, retrieved_at)
            if not record["apply_url"] or record["apply_url"] in seen:
                continue
            seen.add(record["apply_url"])
            records.append(record)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"normalized {len(records)} unique offers from {len(raw_files)} raw files -> {out}")
    return 0


def run_check() -> int:
    key = os.environ.get("SERPER_API_KEY")
    print("providers:")
    print(f"  serper: {'configured (SERPER_API_KEY found)' if key else 'NOT configured - add SERPER_API_KEY to .env'}")
    print("  (this build implements serper only; jsearch/adzuna not implemented)")
    print("built-in site: boards:")
    for domain, name in sorted(BOARDS.items()):
        print(f"  {domain} ({name})")
    return 0


def main(argv: list[str] | None = None) -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="list configured providers and board templates")
    parser.add_argument("--provider", choices=("serper",), help="search provider")
    parser.add_argument("--query", help="search query (for serper: site:-scoped or plain)")
    parser.add_argument("--location", help="optional location appended to the serper query")
    parser.add_argument("--country", help="adzuna only; rejected for serper")
    parser.add_argument("--days", type=int, default=None, help="freshness window in days (approximate: Google qdr buckets)")
    parser.add_argument("--limit", type=int, default=10, help="max results per query (serper num, capped at 100)")
    parser.add_argument("--out", help="output path for raw JSON or normalized results.json")
    parser.add_argument("--normalize", nargs="+", metavar="RAW_GLOB", dest="inputs", help="raw serper JSON files/globs to normalize")
    args = parser.parse_args(argv)

    load_env()

    if args.check:
        return run_check()
    if args.inputs:
        if not args.out:
            die(5, "--normalize requires --out")
        return run_normalize(args)
    if args.provider:
        if not args.query or not args.out:
            die(5, "--provider requires --query and --out")
        if args.country:
            die(5, "--country applies to adzuna only (not implemented in this build)")
        query = f"{args.query} {args.location}" if args.location else args.query
        return run_search(args)
    parser.print_usage()
    die(5, "nothing to do - use --check, --provider ..., or --normalize ...")


if __name__ == "__main__":
    sys.exit(main())
