# Environmental Technologies

Last checked: 2026-12-22. Topic page: https://seedfund.nsf.gov/topics/environmental-technologies/

NSF 26-510 itself does not contain topic descriptions — it says the SBIR/STTR programs
"fund across nearly all technology areas and market sectors; the programs do not
solicit specific technologies"
(https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation).
The topic text below is from NSF's topic page, not the solicitation. Phase I awards
are "up to $305,000 in R&D funding intended to support projects for 6-18 months"
(same solicitation URL).

## What NSF funds

"Environmental Technologies covers a variety of areas of current and emerging
commercial significance," (https://seedfund.nsf.gov/topics/environmental-technologies/)
"including environmental sensing, data, and advanced analytics."
(https://seedfund.nsf.gov/topics/environmental-technologies/)

The page asks applicants to "highlight any aspects of the proposed technology or
approach that address a problem without a current solution."
(https://seedfund.nsf.gov/topics/environmental-technologies/)

**Sub-topics** (titles only — no descriptions were on the page when checked)
(https://seedfund.nsf.gov/topics/environmental-technologies/):
1. Conservation, Adaptation and Restoration
2. Digital Ecosystem for the Environment
3. Emission or Waste Reduction and the Circular Economy
4. Food, Regenerative Agriculture, and Energy
5. Measurement
6. Resiliency
7. Sustainable Community Systems
8. Water Treatment, Resilience, and Sanitation
9. Other Environmental Technologies

## Funded comparables

NSF's award records do not state which Seed Fund topic an award was submitted under;
the mapping to this topic is our judgment.

| Award | Title | Awardee (state) | Award date | Amount | Why comparable |
|---|---|---|---|---|---|
| [2537872](https://api.nsf.gov/services/v1/awards.json?id=2537872) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Deep Learning Framework for Mapping Flood Extent from Unstructured Photos | ISeeChange, Inc. (LA) | 07/06/2026 | $304,018 | Its abstract "turn[s] public photos and videos into near-real-time useful data" to make "real-time maps that help rescuers and city planners see exactly where the water is" — the closest NSF match to **roadwatch**'s flood-detection-from-cameras angle of any award we found. |
| [2507255](https://api.nsf.gov/services/v1/awards.json?id=2507255) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: NIVA: A Multimodal Foundation Model for Actionable Earth System Intelligence | Planette Analytics Inc (WA) | 05/09/2025 | $304,943 | Its abstract builds environmental intelligence to "navigate environmental volatility, including extreme weather (e.g. wildfires, floods, severe storms, heatwaves)" — a broader, foundation-model-scale extreme-weather angle than roadwatch's camera pipeline, but it confirms the topic funds extreme-weather software. |
| [2507556](https://api.nsf.gov/services/v1/awards.json?id=2507556) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Development of a Portable Contaminant Field Screening Device for Rapid Measurement of PFAS in Water. | Wave Lumina Inc (MI) | 05/15/2025 | $305,000 | A portable PFAS-sensing hardware device — it shows the breadth of what this topic funds (Measurement sub-topic), but hardware field-sensing devices are not a fit for our own software-only stack. |

## Fit for our candidate projects

This is our assessment, not NSF's; see `docs/RESEARCH.md` section 4 for the full
write-up ([../RESEARCH.md](../RESEARCH.md)).

- **roadwatch** (flood and road-hazard detection from public DOT cameras) is the
  primary fit, under sub-topic 6 (Resiliency), with Measurement and Digital
  Ecosystem for the Environment as alternates. `docs/RESEARCH.md` section 4's target
  of at least 85% flood-event recall at under 5% false alarms on held-out storms is
  an unproven goal, not a demonstrated result. The same section notes that
  `gods-eye-view` is a fork of a third party's open-source repo and can't be claimed
  as our IP — any pitch has to rest only on our own new pipeline and models.

## Gaps and caveats

- Sub-topic titles for this page had no further descriptive text when checked, so we
  cannot confirm which sub-topic NSF itself would file a camera-based flood-detection
  pitch under beyond our own guess above.
- 2507556 (PFAS hardware) shows this topic's breadth goes well past our own
  software-only capabilities; we include it only to illustrate that range, not as a
  project comparable.

## Sources

- https://seedfund.nsf.gov/topics/environmental-technologies/
- https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- https://seedfund.nsf.gov/what-we-fund/
- [../data/sbir-phase1-ai-software-2025-2026.json](../data/sbir-phase1-ai-software-2025-2026.json)
- [../RESEARCH.md](../RESEARCH.md) (section 4)
