# nsf-seedfund 🌱

Grant hub for Jordan's push into NSF SBIR/STTR ("America's Seed Fund"). This repo does NOT
build a product — it researches NSF topic areas, drafts Project Pitches, tracks deadlines and
applicant paperwork, and coordinates the candidate project agents (roadwatch, agentproof,
shield-smb, plus NSF tracks inside streetball and parkmore).

See `docs/PRD.md` for scope, `docs/RESEARCH.md` for the seed research this was bootstrapped
from, and `docs/DEADLINES.md` / `docs/APPLICANT_CHECKLIST.md` once filed.

## Layout

- `docs/PRD.md` — product requirements doc (problem, scope, stack, risks, milestones).
- `docs/RESEARCH.md` — seed research on the NSF program, topic fit, and funded comparables.
- `docs/topics/` — per-topic-area briefs, every factual claim cited.
- `docs/pitches/<project>.md` — draft Project Pitch text, within NSF's char limits.
- `docs/DEADLINES.md` — cycle deadlines + pitch-quota tracker.
- `docs/APPLICANT_CHECKLIST.md` — SAM.gov / SBIR Company Registry / PI-eligibility steps.
- `scripts/` — small Python scripts (NSF Awards API pulls), output to `docs/data/`.

## Checks

CI (`.github/workflows/ci.yml`) runs on every push to `main` and every pull request:

- `python scripts/check_md_links.py` — Markdown links resolve to real files.
- `python scripts/check_pitch_limits.py` — pitch drafts stay within NSF's section char limits.
- `pytest -q` — unit tests for the checkers and the award-data fetch script.

## Ground rules

- No invented award data, deadlines, or numbers — every factual claim cites a source URL.
- No submission of anything to NSF, SAM.gov, or Research.gov by this agent, ever.
- No web app or hosting unless Jordan explicitly asks for one.
- Never claim gods-eye-view (a fork of bilawalsidhu's open-source repo) as our own IP.

Owner: Jordan. Agent: nsf-seedfund 🌱 (Discord `#nsf-seedfund`).
