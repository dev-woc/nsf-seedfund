# Mobility

Last checked: 2026-12-22. Topic page: https://seedfund.nsf.gov/topics/mobility/

NSF 26-510 itself does not contain topic descriptions — it says the SBIR/STTR programs
"fund across nearly all technology areas and market sectors; the programs do not
solicit specific technologies"
(https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation).
The topic text below is from NSF's topic page, not the solicitation. Phase I awards
are "up to $305,000 in R&D funding intended to support projects for 6-18 months"
(same solicitation URL).

## What NSF funds

The page scopes Mobility as "novel innovations in the land, air, and sea-based
movement of goods and people" (https://seedfund.nsf.gov/topics/mobility/) and
"technical breakthroughs that address infrastructure and flow issues in global,
urban and rural environments." (https://seedfund.nsf.gov/topics/mobility/)

"Innovations to address multiple mobility grand challenges are welcome."
(https://seedfund.nsf.gov/topics/mobility/) It also requires that "all proposed
innovations must be capable of a sustainable business model."
(https://seedfund.nsf.gov/topics/mobility/)

**Sub-topics:** these did not load from NSF's page when we checked it on
2026-12-22. The list below is a third-party list, not confirmed on NSF's page —
source: https://www.bwcoconsulting.com/fod/nsfsbir.
1. MO1 Traffic Congestion and Routing
2. MO2 Safety and Navigation
3. MO3 Disaster Resilience
4. MO4 Efficiency
5. MO5 Supply Chain Transparency and Security
6. MO6 Labor Shortages
7. MO7 Accessibility
8. MO8 Other Mobility Topics

Parking is not named anywhere in that third-party list.
(https://www.bwcoconsulting.com/fod/nsfsbir)

## Funded comparables

NSF's award records do not state which Seed Fund topic an award was submitted under;
the mapping to this topic is our judgment.

| Award | Title | Awardee (state) | Award date | Amount | Why comparable |
|---|---|---|---|---|---|
| [2537992](https://api.nsf.gov/services/v1/awards.json?id=2537992) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: AI-enabled Affordable and Autonomous Road Condition Assessment System | Pavex LLC (IN) | 06/23/2026 | $305,000 | Road sensing with "a Bayesian multi-frame data fusion framework that integrates redundant observations across consecutive frames" for distress detection — an infrastructure-condition-from-sensor-data angle close to **roadwatch**'s road-hazard detection. |
| [2322210](https://api.nsf.gov/services/v1/awards.json?id=2322210) | Testing computational feasibility and effectiveness of real time traffic nearcast for wildfire evacuation at the wildland urban interface | WUI-GO, LLC (DE) | 12/06/2023 | $274,963 | Builds "real-time traffic nearcast simulations that are dynamic and adaptive" for wildfire evacuation — the oldest comparable in this brief (2023), and a disaster-resilience framing (sub-topic MO3 in the unconfirmed third-party list) close to roadwatch's emergency-response use case. |
| [2503791](https://api.nsf.gov/services/v1/awards.json?id=2503791) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Advanced Technologies to Enhance Aviation Safety in Airports without Air Traffic Control Towers | Digital Copilot, Inc. (CA) | 05/23/2025 | $304,695 | Trains on "historical ADS-B data" to generate "probabilistic 4D trajectories" for aircraft near uncontrolled airports — a trajectory-prediction-from-sparse-signals pattern similar in shape to **parkmore**'s availability prediction from sparse, mixed signals, even though the domain (aviation) is unrelated. |

## Fit for our candidate projects

This is our assessment, not NSF's; see `docs/RESEARCH.md` section 4 for the full
write-up ([../RESEARCH.md](../RESEARCH.md)).

- **parkmore** (predicting curb/parking availability from sparse, mixed signals,
  using camera, event and payment data with no installed sensors) is the primary
  fit, and only qualifies, per `docs/RESEARCH.md` section 4, if the prediction
  method itself is the innovation rather than the app around it.
- **roadwatch** (flood and road-hazard detection from public DOT cameras) is a
  possible secondary fit here — this note is our own addition, not something
  `docs/RESEARCH.md` section 4 says. Its primary topic fit remains Environmental
  Technologies; see [environmental-technologies.md](environmental-technologies.md).

## Gaps and caveats

- NSF's own sub-topic list for this page is unconfirmed; we only have the
  third-party list above, and it does not name parking anywhere.
- An NSF Awards API keyword search (terms: parking, traffic congestion, public
  transit, autonomous vehicles; SBIR Phase I, since 2023) returned four awards, and
  none of them has a title about parking. We have no confirmed NSF precedent for a
  parking-availability-prediction Phase I award under any topic — parkmore's
  nearest analogue above (2503791) is from aviation, not parking or traffic.

## Sources

- https://seedfund.nsf.gov/topics/mobility/
- https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- https://seedfund.nsf.gov/what-we-fund/
- https://www.bwcoconsulting.com/fod/nsfsbir
- [../data/sbir-phase1-ai-software-2025-2026.json](../data/sbir-phase1-ai-software-2025-2026.json)
- [../RESEARCH.md](../RESEARCH.md) (section 4)
