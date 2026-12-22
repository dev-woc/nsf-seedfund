# Advanced Systems for Scalable Analytics

Last checked: 2026-12-22. Topic page: https://seedfund.nsf.gov/topics/advanced-analytics/

NSF 26-510 itself does not contain topic descriptions — it says the SBIR/STTR programs
"fund across nearly all technology areas and market sectors; the programs do not
solicit specific technologies"
(https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation).
The topic text below is from NSF's topic page, not the solicitation. Phase I awards
are "up to $305,000 in R&D funding intended to support projects for 6-18 months"
(same solicitation URL).

## What NSF funds

The topic "focuses on innovations needed for building systems"
(https://seedfund.nsf.gov/topics/advanced-analytics/) that handle "large and
ever-increasing volumes of structured, semi-structured and unstructured data."
(https://seedfund.nsf.gov/topics/advanced-analytics/)

It calls out "innovative knowledge management and data mining technologies that
complement deep learning" (https://seedfund.nsf.gov/topics/advanced-analytics/) and
"technologies for continual learning in dynamic environments."
(https://seedfund.nsf.gov/topics/advanced-analytics/)

**Sub-topics** (https://seedfund.nsf.gov/topics/advanced-analytics/):
1. Building Analytical System for Learning from Dynamic Environments
2. Data Mining, Machine Learning (Non-deep learning-based), and Reinforcement Learning
3. Decision Support and Optimization
4. Knowledge and Data Management Technologies
5. Marketplaces for Data and Models
6. Novel Visualization Technologies
7. Software Technologies for Scalable Analytical Systems
8. Other Novel Technologies

## Funded comparables

NSF's award records do not state which Seed Fund topic an award was submitted under;
the mapping to this topic is our judgment.

| Award | Title | Awardee (state) | Award date | Amount | Why comparable |
|---|---|---|---|---|---|
| [2451100](https://api.nsf.gov/services/v1/awards.json?id=2451100) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Scalable AI-Enabled Automated Pricing Tool for Service Industries | Pricing Service, Inc. (CO) | 07/31/2025 | $299,700 | Its abstract builds a platform "capable of operating effectively in data-scarce and competitive environments" for dynamic pricing — forecasting/decision-support from scarce data, close to **parkmore**'s availability-prediction problem under sub-topic 3 (Decision Support and Optimization). |
| [2537954](https://api.nsf.gov/services/v1/awards.json?id=2537954) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Automated Semantic Tagging for Tracking High-Impact Financial Flows | Bonne Terre Consulting LLC (VA) | 07/01/2026 | $304,994 | The "primary technical challenge involves fusing high-dimensionality unstructured text with structured reports" — fusing unstructured and structured data at scale, the same general problem shape as **roadwatch**'s fusion of uncalibrated camera feeds with water-level/rain-gauge data under sub-topics 1 and 3. |

## Fit for our candidate projects

This is our assessment, not NSF's; see `docs/RESEARCH.md` section 4 for the full
write-up ([../RESEARCH.md](../RESEARCH.md)).

- **roadwatch** (flood and road-hazard detection from public DOT cameras) is an
  alternate fit here, under sub-topics 1 (Building Analytical System for Learning
  from Dynamic Environments) and 3 (Decision Support and Optimization) — its primary
  topic fit is Environmental Technologies; see
  [environmental-technologies.md](environmental-technologies.md).
- **parkmore** (predicting curb/parking availability from sparse, mixed signals) is
  an alternate fit here, under sub-topic 3 (Decision Support and Optimization).
  `docs/RESEARCH.md` section 4 notes parkmore only qualifies if the prediction
  method itself is the innovation, not the app around it.

## Gaps and caveats

- We found only two comparables in the snapshot that map to this topic rather than a
  more specific one (Environmental, Mobility); both are adjacent matches, not direct
  precedents for roadwatch or parkmore.

## Sources

- https://seedfund.nsf.gov/topics/advanced-analytics/
- https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- https://seedfund.nsf.gov/what-we-fund/
- [../data/sbir-phase1-ai-software-2025-2026.json](../data/sbir-phase1-ai-software-2025-2026.json)
- [../RESEARCH.md](../RESEARCH.md) (section 4)
