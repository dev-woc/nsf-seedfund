# Project Pitch draft: roadwatch

**Status:** draft, not submitted. Last checked 2026-12-22. Applicant: TBD (Jordan). Principal Investigator: TBD (Jordan).

## Character counts

| Section | Count | Limit | Remaining |
|---|---|---|---|
| Technology Innovation | 3422 | 3500 | 78 |
| Technical Objectives & Challenges | 3210 | 3500 | 290 |
| Market Opportunity | 1602 | 1750 | 148 |
| Company & Team | 1124 | 1750 | 626 |

## Technology Innovation
<!-- chars: 3422/3500 -->

Florida DOT traffic cameras offer a near-real-time view of roads during storms. Streaming video is available only through the FL511 website; API access to live data or camera still images requires signed forms, a $1,000 initial fee and a $500 annual maintenance fee. Use of FDOT data and video must comply with Florida Administrative Code Rule 60GG-4.002, and remote access to non-open data from outside the continental United States is prohibited without written FDOT approval [12]. The feed is also hard to analyze: the cameras are uncalibrated, and a large share of Miami-Dade camera image URLs return 404 [13]. The project expects uneven image quality, storm-time outages and few flood labels, and will measure each. A detector has to survive this missingness, not assume it away.

This project's untested hypothesis is that three elements combined can detect road flooding on held-out storms and on cameras never seen during training, without collecting per-camera flood labels: (1) a self-supervised baseline for each camera that models its own normal appearance across time of day, weather and pose, so a frame can be compared to what that specific camera usually looks like, not a generic flood template; (2) a change-detection stage trained to separate standing water from wet pavement, glare, shadow and camera movement, the confusions that make naive frame-differencing unreliable; and (3) fusion across neighbouring cameras and independent rain or water-level gauges, where a dark camera is treated as missing evidence, not as evidence of no flood. Whether these three elements, combined, generalize to unseen cameras and storms is the open technical question this project would test.

The proposed target is at least 85% flood-event recall at under 5% false alarms on held-out storms and cameras. False alarms are the share of non-flood camera time windows that trigger an alert; because floods are rare, precision is reported alongside recall rather than a single aggregate accuracy figure.

Related work points at the gap without closing it. BayFlood [4] combines zero-shot vision-language flood classification with a spatial Bayesian model on 1.4 million dashcam images; 65.8% of images flagged in its primary dataset were truly flooded. It uses moving dashcams, not fixed cameras, and its classifier evaluation reports precision and false omission rate rather than recall. OpenSafe Fusion [5] fuses public sources, including cameras, to estimate road-network flood coverage (about 60% of links observed in a Hurricane Harvey replay), but reports coverage, not per-camera accuracy. Dale et al. [6] reach 90-93% segmentation IoU with SAM2 and lidar on two trail cameras, but need manual point prompts per camera, with most errors from vegetation, fences, vehicles and reflections, and cameras rotating 13-24 degrees between events. ClearObject FloodDetect [7] advertises flood detection on existing traffic cameras with per-camera calibration, but publishes no accuracy figure or named customer. None of this is claimed as first or only; the gap targeted here is fixed, uncalibrated, intermittently dead camera networks with no per-camera flood labels, evaluated with whole storms and cameras held out.

Whether a label-light, fusion-based approach clears a fixed recall/false-alarm bar on unseen storms and cameras is unknown at the outset, which is the outcome-uncertain technical risk this program funds.

## Technical Objectives & Challenges
<!-- chars: 3210/3500 -->

The work is organized into four objectives, each stated as a target to be tested, not a result already achieved.

O1 — Data and benchmark: build a storm-separated benchmark drawing on permitted camera imagery, holding out whole storms and whole cameras (not just individual frames) for evaluation, logging camera outages, and pairing each labeled window with independent evidence of flooding (rain gauges, water-level gauges, or official flood reports) rather than relying on visual inspection alone as ground truth.

O2 — Baselines: test the proposed per-camera self-supervised baseline against two comparison points — a supervised image classifier trained on whatever labeled frames exist, and a zero-shot vision-language model in the style of BayFlood [4] — to establish whether the self-supervised approach is competitive without per-camera flood labels.

O3 — Fusion: compare the proposed cross-camera and gauge-fusion approach against single-camera detection alone, including runs that simulate feed loss (dropping cameras or gauges across a range of loss rates, including those measured in O1), to test whether fusion degrades gracefully or collapses when evidence goes missing.

O4 — End-to-end test: measure the full pipeline against the proposed target of at least 85% recall at under 5% false alarms on held-out storms, reporting confidence intervals rather than point estimates, and breaking results out separately for night and rain conditions rather than only an aggregate figure.

Technical challenges expected across these objectives: positive (flooded) examples are rare relative to total camera-hours, so training and evaluation have to work under severe class imbalance; ground truth itself is uncertain, since even gauge and report data lag or miss localized street flooding; night and rain conditions degrade image quality in ways that resemble flooding (glare, reflection, wet pavement) or hide it entirely; camera movement from wind or mounting drift breaks frame-to-frame comparison; outages may be correlated with the storms being studied, if power or connectivity fails at the same time; and a model tuned on one set of cameras has to transfer to cameras it has never seen, with different mounting, lensing and scene geometry.

Go/no-go: if the end-to-end pipeline does not reach the proposed 85%/5% target on held-out storms, the deliverable becomes the benchmark itself plus a documented account of which component (baseline, change detection, or fusion) was the limiting factor, rather than a shipped detector. This is R&D rather than routine engineering because, to our knowledge, the three-element combination has not been shown to generalize to unseen cameras and storms without per-camera labels; the systems reviewed above either need per-camera calibration and labels, run on moving dashcams instead of fixed infrastructure, or report coverage rather than accuracy, so there is no existing recipe to follow.

Debris and blockage detection (downed trees or flood-displaced objects obstructing a lane) is treated as a secondary, exploratory hazard class alongside flooding, reusing the same camera feeds and fusion architecture, but it is not part of the primary 85%/5% target.

## Market Opportunity
<!-- chars: 1602/1750 -->

The first intended customers are county emergency management agencies and state departments of transportation. In Florida, FDOT's regional transportation management centers monitor roads using highway camera feeds [14], so the first deployment target is a network that a state DOT already runs. The working assumption, to be tested in customer discovery, is that both groups would value faster, more automated flood awareness during storms. Later customers could be insurers and logistics or fleet-routing operators that need road-passability information.

The National Weather Service states that "More than 50% of all flood fatalities are vehicle-related" [8]. A 2012 FHWA report put weather-delay costs to trucking at $8.659 billion, across all weather conditions, not floods specifically [9]. Private flood insurance was $1.24 billion in US direct written premium in 2025 [10], and Florida alone holds 1,767,045 NFIP policies, 38.93% of the US total, as of April 2026 [11] — context for why Florida is a reasonable first geography, not a measure of this project's addressable market.

Two recent NSF Phase I comparables show the funder treats this problem area as live: ISeeChange [1] was awarded $304,018 to turn individual smartphone flood photos into georeferenced flood maps, and PAVEX [2] was awarded $305,000 for low-cost vehicle-mounted road-condition sensing, not flood detection. Both are evidence that NSF funds adjacent work in this cycle, not evidence of demand for this specific project; no market size, price, customer, pilot, or letter of support is claimed here, as none exists yet.

## Company & Team
<!-- chars: 1124/1750 -->

Applicant company: TBD (Jordan). Principal Investigator: TBD (Jordan). Company history: TBD (Jordan). NSF award history: TBD (Jordan). Commercial lead, advisors and partners: TBD (Jordan); none are named yet.

The project needs three skill areas, with staffing for each TBD (Jordan): computer vision (self-supervised learning, change detection, model evaluation under class imbalance), geospatial and hydrology (gauge data, flood-extent mapping, defining what counts as a storm event for benchmarking), and public-sector sales (selling into county emergency management and state DOT procurement cycles).

Current status is early stage and pre-feasibility: no detection results have been measured yet, and the benchmark, self-supervised baselines and fusion approach described in Technology Innovation and Technical Objectives & Challenges do not exist today. The data pipeline and detection method will be the project's own, written for this work. Third-party baselines, pretrained model components, and gauge or flood-report data may be used under their respective licenses and terms, and will be identified as third-party.

## References

1. ISeeChange — NSF award 2537872, "SBIR Phase I: Deep Learning Framework for Mapping Flood Extent from Unstructured Photos." ISEECHANGE, Inc., New Orleans, LA; $304,018; 07/15/2026-12/31/2026. https://api.nsf.gov/services/v1/awards/2537872.json — see also [the comparables snapshot](../data/sbir-phase1-ai-software-2025-2026.json).
2. PAVEX — NSF award 2537992, "SBIR Phase I: AI-enabled Affordable and Autonomous Road Condition Assessment System." PAVEX LLC, West Lafayette, IN; $305,000; 07/01/2026-12/31/2027. https://api.nsf.gov/services/v1/awards/2537992.json — see also [the comparables snapshot](../data/sbir-phase1-ai-software-2025-2026.json).
3. NSF Project Pitch information (character limits, scope guidance). https://seedfund.nsf.gov/apply/project-pitch-information/
4. BayFlood (Franchi et al.). Preprint, source of the figures cited: https://arxiv.org/abs/2503.14754. Journal version, *Improving flood detection with large-scale dashboard camera data*: https://pmc.ncbi.nlm.nih.gov/articles/PMC13522533/
5. OpenSafe Fusion (Rice University, 2024). https://techxplore.com/news/2024-08-ai-real-roads.html
6. Dale et al. (HESS, 17 April 2026). https://hess.copernicus.org/articles/30/2183/2026/
7. ClearObject FloodDetect (commercial competitor page). https://clearobject.com/flood-detection-vision-ai
8. National Weather Service, flood safety messaging. https://www.weather.gov/wrn/flood-sm
9. FHWA-JPO-13-023, "Weather Delay Costs to Trucking" (November 2012). https://rosap.ntl.bts.gov/view/dot/3384
10. NAIC, private flood insurance report, US direct written premium (May 14, 2026). https://content.naic.org/sites/default/files/call_materials/PrivateFlood_May2026_0.pdf
11. NAIC, same report, Florida NFIP policy count, slide 12. https://content.naic.org/sites/default/files/call_materials/PrivateFlood_May2026_0.pdf
12. FL511 contact / API access page (fees, forms, streaming-video note, Rule 60GG-4.002 and geographic access restrictions). https://fl511.com/contact
13. roadwatch README (GitHub, dev-woc/roadwatch; kickoff status, 2026-12-17). https://github.com/dev-woc/roadwatch
14. FDOT, Regional Transportation Management Centers. https://www.fdot.gov/traffic/its/regional-transportation-management-centers

## Open items (Jordan)

- Applicant company name and UEI, PI name, and full team — all currently TBD.
- FL511 access: the contact page [12] sets a $1,000 initial fee, a $500 annual maintenance fee and signed forms for API access. It requires use of FDOT data and video to comply with Florida Administrative Code Rule 60GG-4.002, and prohibits remote access to non-open data from outside the continental United States without written FDOT approval. Get written confirmation from FDOT that the intended commercial use and image retention are permitted under these terms.
- Confirmation of the false-alarm definition used in Technology Innovation (share of non-flood camera time windows that trigger an alert) before it's treated as final.
- Feasibility results (even partial) to add before submission — no detection numbers exist yet.
- IP note: an existing visualization tool called gods-eye-view is a fork of bilawalsidhu's open-source repository and is not claimed as this project's IP; that name is deliberately kept out of the four pitch sections above.
