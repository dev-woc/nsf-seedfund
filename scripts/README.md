# scripts/

Small Python scripts (stdlib only, no framework) that pull NSF award data for comparables and
check Markdown links / pitch character limits.

## fetch_awards.py

Pulls NSF Awards API results into a JSON snapshot under `docs/data/`, for use as funded-award
comparables. See `docs/data/README.md` for the header format and field allowlist.

```
python scripts/fetch_awards.py --name sbir-phase1-ai-software-2025-2026 \
  --keyword '("artificial intelligence" OR "machine learning")' \
  --date-start 01/01/2025
```

`--keyword` is passed to the NSF API unchanged, so it accepts quoted phrases and `OR`. In
testing, the NSF search parser silently returned zero results for two quoted phrases joined
with a bare `OR` (no parentheses, no third plain term) -- wrapping the expression in
parentheses, as above, is required to get real matches.

Run `python scripts/fetch_awards.py --help` for all flags. No API key is required for this
endpoint today; if NSF ever requires one, it must be read from an environment variable.
