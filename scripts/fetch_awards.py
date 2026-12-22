"""Pull NSF Awards API results into a JSON snapshot for funded-award comparables.

No API key is required for this endpoint today. If NSF ever requires one, it must be read
from an environment variable -- never hard-coded or passed on the command line.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any

API_URL = "https://api.nsf.gov/services/v1/awards.json"
PAGE_SIZE = 25
USER_AGENT = "fetch-awards/1.0"
REQUEST_TIMEOUT = 30

# Fields kept from the raw API record. Raw records also include PI emails/phone numbers,
# PO emails/phone numbers and awardee street addresses -- this repo is public, so those are
# dropped here rather than relying on the API's (non-functional) printFields parameter.
_ALLOWED_FIELDS = (
    "id",
    "title",
    "awardeeName",
    "awardeeCity",
    "awardeeStateCode",
    "date",
    "startDate",
    "expDate",
    "estimatedTotalAmt",
    "fundsObligatedAmt",
    "fundProgramName",
    "transType",
    "program",
    "abstractText",
)
_INT_FIELDS = ("estimatedTotalAmt", "fundsObligatedAmt")

_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
_DATE_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")


def validate_name(name: str) -> str:
    if not _NAME_RE.match(name):
        raise ValueError(
            f"invalid --name {name!r}: must match [A-Za-z0-9._-]+ and start with alphanumeric"
        )
    return name


def validate_date(value: str, flag: str) -> str:
    if not _DATE_RE.match(value):
        raise ValueError(f"invalid {flag} {value!r}: expected mm/dd/yyyy")
    try:
        datetime.datetime.strptime(value, "%m/%d/%Y")
    except ValueError as exc:
        raise ValueError(f"invalid {flag} {value!r}: expected mm/dd/yyyy") from exc
    return value


def build_url(
    *,
    fund_program_name: str,
    keyword: str | None = None,
    date_start: str | None = None,
    date_end: str | None = None,
    rpp: int = PAGE_SIZE,
    offset: int = 0,
) -> str:
    """Build the request URL. fundProgramName is quoted to avoid matching Phase II/STTR too."""
    params: dict[str, str] = {
        "fundProgramName": f'"{fund_program_name}"',
        "rpp": str(rpp),
        "offset": str(offset),
    }
    if keyword:
        params["keyword"] = keyword
    if date_start:
        params["dateStart"] = date_start
    if date_end:
        params["dateEnd"] = date_end
    return f"{API_URL}?{urllib.parse.urlencode(params)}"


def parse_response(payload: dict[str, Any]) -> tuple[list[dict[str, Any]], int]:
    """Parse a raw decoded JSON response body into (awards, total_count)."""
    response = payload.get("response")
    if not isinstance(response, dict):
        raise ValueError("malformed response: missing 'response'")

    notifications = response.get("serviceNotification")
    if notifications:
        messages = "; ".join(
            f"{n.get('notificationCode', '?')}: {n.get('notificationMessage', '?')}"
            for n in notifications
        )
        raise ValueError(f"NSF API error: {messages}")

    if "award" not in response:
        raise ValueError("malformed response: missing 'award'")
    metadata = response.get("metadata")
    if not isinstance(metadata, dict):
        raise ValueError("malformed response: missing 'metadata'")

    awards = response["award"]
    total_count = int(metadata.get("totalCount", 0))
    return awards, total_count


def _to_int(value: Any) -> int | None:
    if value is None or value == "":
        return None
    return int(value)


def normalize_award(raw: dict[str, Any]) -> dict[str, Any]:
    """Keep only the public-safe allowlisted fields from a raw award record."""
    normalized: dict[str, Any] = {}
    for field in _ALLOWED_FIELDS:
        value = raw.get(field)
        if field in _INT_FIELDS:
            value = _to_int(value)
        normalized[field] = value
    return normalized


PageFetcher = Callable[[str], dict[str, Any]]


def default_page_fetcher(url: str) -> dict[str, Any]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_all(
    *,
    fund_program_name: str,
    keyword: str | None = None,
    date_start: str | None = None,
    date_end: str | None = None,
    max_results: int | None = None,
    page_fetcher: PageFetcher | None = None,
) -> tuple[list[dict[str, Any]], int]:
    """Page through the API, deduping by id. Returns (normalized awards, total_count)."""
    if page_fetcher is None:
        page_fetcher = default_page_fetcher
    awards_by_id: dict[str, dict[str, Any]] = {}
    offset = 0
    total_count: int | None = None

    while True:
        url = build_url(
            fund_program_name=fund_program_name,
            keyword=keyword,
            date_start=date_start,
            date_end=date_end,
            rpp=PAGE_SIZE,
            offset=offset,
        )
        payload = page_fetcher(url)
        page_awards, page_total_count = parse_response(payload)
        total_count = page_total_count

        if total_count == 0:
            break

        if not page_awards:
            raise ValueError(f"unexpected empty page at offset {offset} (totalCount={total_count})")

        for raw in page_awards:
            normalized = normalize_award(raw)
            award_id = normalized["id"]
            awards_by_id[award_id] = normalized

        offset += PAGE_SIZE

        expected = total_count if max_results is None else min(total_count, max_results)
        if offset >= expected or (max_results is not None and len(awards_by_id) >= max_results):
            break

    awards = list(awards_by_id.values())
    expected_count = total_count if max_results is None else min(total_count, max_results)
    if len(awards) < expected_count:
        raise ValueError(
            f"short result: got {len(awards)} unique awards, expected {expected_count}"
        )
    if max_results is not None:
        awards = awards[:max_results]

    return awards, total_count


def build_snapshot(
    *,
    fund_program_name: str,
    keyword: str | None = None,
    date_start: str | None = None,
    date_end: str | None = None,
    max_results: int | None = None,
    page_fetcher: PageFetcher | None = None,
) -> dict[str, Any]:
    awards, total_count = fetch_all(
        fund_program_name=fund_program_name,
        keyword=keyword,
        date_start=date_start,
        date_end=date_end,
        max_results=max_results,
        page_fetcher=page_fetcher,
    )

    query: dict[str, Any] = {"fundProgramName": fund_program_name}
    if keyword:
        query["keyword"] = keyword
    if date_start:
        query["dateStart"] = date_start
    if date_end:
        query["dateEnd"] = date_end

    del total_count  # the snapshot reports the awards actually returned, not the raw API total
    return {
        "fetched_at": datetime.datetime.now(datetime.UTC).isoformat(),
        "source": API_URL,
        "query": query,
        "total_count": len(awards),
        "award_count": len(awards),
        "awards": awards,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--name",
        required=True,
        help="output file stem, written to docs/data/<name>.json",
    )
    parser.add_argument(
        "--fund-program",
        default="SBIR Phase I",
        help='fundProgramName to query, quoted automatically (default: "SBIR Phase I")',
    )
    parser.add_argument("--keyword", default=None, help="NSF keyword query, e.g. a quoted phrase")
    parser.add_argument("--date-start", default=None, help="mm/dd/yyyy")
    parser.add_argument("--date-end", default=None, help="mm/dd/yyyy")
    parser.add_argument("--max-results", type=int, default=None, help="cap the number of results")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    try:
        validate_name(args.name)
        if args.date_start:
            validate_date(args.date_start, "--date-start")
        if args.date_end:
            validate_date(args.date_end, "--date-end")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    try:
        snapshot = build_snapshot(
            fund_program_name=args.fund_program,
            keyword=args.keyword,
            date_start=args.date_start,
            date_end=args.date_end,
            max_results=args.max_results,
        )
    except (ValueError, urllib.error.URLError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if snapshot["award_count"] == 0:
        print("error: query returned zero results", file=sys.stderr)
        return 1

    repo_root = Path(__file__).resolve().parent.parent
    out_path = repo_root / "docs" / "data" / f"{args.name}.json"
    out_path.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {out_path} ({snapshot['award_count']} awards)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
