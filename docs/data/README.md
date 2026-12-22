# docs/data/

Plain JSON/CSV snapshots pulled from the NSF Awards API by `scripts/`, each with a fetch-date
header, used as funded-award comparables.

## Header fields

Every snapshot is a JSON object with:

- `fetched_at` -- UTC ISO 8601 timestamp of the fetch.
- `source` -- the NSF Awards API endpoint queried.
- `query` -- the parameters sent (excluding `offset`/`rpp` paging).
- `total_count` / `award_count` -- both equal the number of awards in `awards` (a non-empty
  list; `--max-results`, if used, truncates all three together).
- `awards` -- one object per award, restricted to a public-safe field allowlist (`id`, `title`,
  `awardeeName`, `awardeeCity`, `awardeeStateCode`, `date`, `startDate`, `expDate`,
  `estimatedTotalAmt`, `fundsObligatedAmt`, `fundProgramName`, `transType`, `program`,
  `abstractText`). The raw API response includes PI/PO emails, phone numbers and awardee street
  addresses; those are dropped before anything is written, because this repo is public.

## sbir-phase1-ai-software-2025-2026.json

SBIR Phase I awards with `date` on or after 01/01/2025 whose title or abstract matches
`"artificial intelligence" OR "machine learning"`. Regenerate with:

```
python scripts/fetch_awards.py --name sbir-phase1-ai-software-2025-2026 \
  --keyword '("artificial intelligence" OR "machine learning")' \
  --date-start 01/01/2025
```

This is a **keyword** search, not a title-only search, so it also matches awards where AI/ML is
mentioned incidentally in the abstract (e.g. as a market context rather than the core
technology). Some hits are therefore only loosely AI-related -- review each award's title and
abstract before citing it as a comparable.
