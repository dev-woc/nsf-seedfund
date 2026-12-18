# PRD — nsf-seedfund

Status: v1 draft, 2026-12-17. Owner: Jordan. Agent: nsf-seedfund 🌱.

## 1. Problem

Jordan is pushing multiple product teams ("roadwatch", "agentproof", "shield-smb", plus NSF
tracks inside "streetball" and "parkmore") at NSF's America's Seed Fund (SBIR/STTR) at once.
Each program only allows 2 Project Pitches per company per 12 months and 1 under review at a
time, so the real bottleneck isn't ideas — it's doing the research, framing, and paperwork fast
enough to have a ready, defensible pitch for every deadline window, and picking which two
projects actually get submitted each cycle.

Today there's no single place that:
- tracks what NSF funds, by topic area, with sources (so claims in a pitch are defensible,
  not invented);
- turns candidate projects into pitch-ready drafts within NSF's hard character limits;
- tracks applicant paperwork (SAM.gov UEI, PI employment rules, company eligibility) per
  candidate company; or
- keeps deadlines and pitch-quota usage visible so Jordan doesn't miss a window or over-pitch.

## 2. Users

- **Jordan** (primary/only user). Makes every submission decision: which company applies,
  which project gets a pitch slot, when to register with SAM.gov, final go/no-go on anything
  sent to NSF. This agent never submits to NSF or SAM on his behalf.
- **Candidate project agents** (roadwatch, agentproof, shield-smb, streetball, parkmore)
  consume topic briefs and pitch drafts produced here; they don't write to this repo.

## 3. v1 scope

1. `docs/topics/<topic>.md` — one brief per NSF topic area relevant to our stack (Super
   Intelligence Apps/Fundamentals, Cybersecurity, Environmental Tech, Analytics, Mobility,
   etc.), each citing source URLs for every factual claim (solicitation text, awards API).
2. `docs/pitches/<project>.md` — draft Project Pitch text for each candidate project, split
   into NSF's 4 required sections (Technology Innovation 3,500 chars; Technical Objectives &
   Challenges 3,500; Market Opportunity 1,750; Company & Team 1,750), with a running char count
   so a draft is never over limit when handed to Jordan.
3. `docs/DEADLINES.md` — the recurring Mar/Jul/Nov first-Wednesday full-proposal deadlines,
   next = March 4, 2027, pitch-response lead time, and per-project pitch-quota tracking
   (2/12mo per company, max 3 lifetime per project).
4. `docs/APPLICANT_CHECKLIST.md` — step-by-step applicant setup: SAM.gov UEI, SBIR Company
   Registry, Research.gov account, PI >=20hr/wk + 51% rule, >=50% US ownership, all documented
   as "what Jordan needs to do", never auto-filed.
5. Small Python scripts (`scripts/`) to pull NSF award data from
   `https://api.nsf.gov/services/v1/awards.json` for comparables, written to
   `docs/data/` as plain JSON/CSV snapshots with a fetch-date header — no live dashboard.
6. Weekly-ish refresh of `docs/topics/` and `docs/DEADLINES.md` as solicitations or award data
   change; flagged in the channel, not auto-applied.

## 4. Out of scope (v1)

- No web app, no database, no hosting. This is a Markdown + small-script repo; there's no
  product to deploy (SOUL.md: "No web app unless Jordan asks").
- No submission of anything to NSF, SAM.gov, or Research.gov. Ever, by this agent.
- No invented award numbers, deadlines, or eligibility facts — every factual claim needs a
  cited source URL inline or in a references section.
- No claiming gods-eye-view (fork of bilawalsidhu's repo) as our own IP in any pitch.
- No building the actual candidate products (roadwatch, agentproof, etc.) — that's those
  agents' job; we only coordinate NSF framing/paperwork for them.
- No picking which two projects get pitched in a given cycle without Jordan's explicit sign-off.

## 5. Stack

- **House default is Next.js + Neon on Vercel, but this project has no web app**, per SOUL.md's
  explicit override ("No web app unless Jordan asks... Markdown + small Python scripts"). If
  Jordan later wants a dashboard (e.g. live deadline/quota tracker), default to Next.js + Neon
  on Vercel at that point — flagged here as **TBD (Jordan): build a web dashboard later, default
  = no, stay Markdown-only unless asked**.
- Repo: `dev-woc/nsf-seedfund` (public), local `/run/media/jordan/WOC/code/nsf-seedfund`.
- Scripts: Python 3, stdlib + `requests`, no framework.
- Tracking: Linear (team WAY, project id `916da75d-64e8-45e1-82c3-1642cec9b7a7`).

## 6. Data sources

- NSF "What We Fund": https://seedfund.nsf.gov/what-we-fund/
- Current solicitation NSF 26-510 (+ 26-511 scientific-instrumentation pilot) — cite the exact
  solicitation PDF/page per claim, not this PRD, in topic briefs.
- NSF Awards API: `https://api.nsf.gov/services/v1/awards.json` (filter
  `fundProgramName=SBIR Phase I` or similar) for funded-award comparables.
- Seed research already compiled: `/run/media/jordan/WOC/nsf-sbir/RESEARCH.md` (copied into
  this repo's `docs/RESEARCH.md`).
- SAM.gov (https://sam.gov) for UEI registration steps — read-only reference, no account
  action taken by this agent.

## 7. Risks

- **Pitch-quota scarcity**: only 2 pitches/12mo per company, 1 under review at a time. Picking
  wrong burns a scarce slot. Mitigation: research every angle, let Jordan pick submission order.
- **Applicant entity undecided**: which company applies is **TBD (Jordan)** — default assumption
  for v1 drafting is "a new/existing small business Jordan designates", no SAM.gov UEI exists
  yet. This blocks any real pitch submission date until resolved.
- **Stale facts**: NSF reauthorization, dollar caps, and deadlines can change between
  solicitation cycles; SOUL.md requires re-verification before relying on anything in a pitch.
  Mitigation: every topic brief/pitch cites its source URL and a last-checked date.
- **Rejected-pitch risk**: NSF returns incremental-product pitches without review. Mitigation:
  every draft pitch must name an explicit unproven technical hypothesis with measurable targets
  before being handed to Jordan, not just a product description.
- **IP conflict**: roadwatch's camera-ingestion work sits near gods-eye-view (an open-source
  fork); any pitch must rest only on our own pipeline/model work, not the forked repo.
- **Coordination lag**: candidate project agents (roadwatch, agentproof, etc.) iterate on their
  own repos; a topic brief or pitch draft here can drift out of sync with their actual tech
  state. Mitigation: `report_to_agent.py` on every handoff, per Jordan's standing rule.

## 8. Milestones (v1)

1. Scaffold: repo structure (`docs/topics/`, `docs/pitches/`, `docs/data/`, `scripts/`), CI
   that lints Markdown links and checks pitch section char-limits, a trivial test runner.
2. `docs/DEADLINES.md` — full cycle + pitch-quota tracker, sourced.
3. `docs/APPLICANT_CHECKLIST.md` — SAM.gov/SBIR Company Registry/PI-eligibility checklist.
4. NSF award-data pull script (`scripts/fetch_awards.py`) + first `docs/data/` snapshot of
   software/AI SBIR Phase I comparables.
5. Topic briefs for the "strong fit" topics (SI Apps/Fundamentals, Cybersecurity, Environmental
   Tech, Analytics, Mobility) with cited sources.
6. Pitch draft #1: `docs/pitches/roadwatch.md` (highest-readiness candidate per seed research),
   within the 4 NSF section char limits.
7. Pitch draft #2: `docs/pitches/agentproof.md` or `docs/pitches/shield-smb.md` (**TBD (Jordan):
   which gets the second 2027 pitch slot; default = agentproof, per seed research's
   recommendation**).

## 9. Open questions — TBD (Jordan)

- **TBD (Jordan): which company/entity is the SBIR applicant?** Default assumed: none yet;
  nothing can be pitched to NSF until a real company + SAM.gov UEI exists.
- **TBD (Jordan): who is the PI (must work >=20hr/wk for the applicant company, 51% rule)?**
  Default: unresolved, flagged per pitch draft.
- **TBD (Jordan): pitch order after ROADWATCH #1 — AGENTPROOF or SHIELD-SMB for slot #2?**
  Default: AGENTPROOF (per RESEARCH.md's recommendation; live topic area, clearer novel R&D).
- **TBD (Jordan): build a tracking web dashboard later, or stay Markdown-only?** Default: stay
  Markdown-only until Jordan asks for a dashboard.
