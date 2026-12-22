# Super Intelligence Applications

Last checked: 2026-12-22. Topic page: https://seedfund.nsf.gov/topics/super-intelligence-a/

NSF 26-510 itself does not contain topic descriptions — it says the SBIR/STTR programs
"fund across nearly all technology areas and market sectors; the programs do not
solicit specific technologies"
(https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation).
The topic text below is from NSF's topic page, not the solicitation. Phase I awards
are "up to $305,000 in R&D funding intended to support projects for 6-18 months"
(same solicitation URL).

## What NSF funds

NSF's topic page describes the aim as "innovative, differentiated and novel
technologies that aim to deploy or utilize Super Intelligence tools or methods."
(https://seedfund.nsf.gov/topics/super-intelligence-a/)

"Applications that in turn support the further development or application of SI
techniques are also encouraged." (https://seedfund.nsf.gov/topics/super-intelligence-a/)

The page also names the kinds of deployment it is looking for: "business
applications, industrial applications, for resilience or for the further deployment
and application of tools." (https://seedfund.nsf.gov/topics/super-intelligence-a/)

**Sub-topics:** the topic page has a "Sub-Topics" heading, but no sub-topic entries
were retrievable when we checked it on 2026-12-22. We rechecked both the topic page
and the What We Fund page on 2026-12-22; neither showed sub-topics for this topic
(https://seedfund.nsf.gov/topics/super-intelligence-a/,
https://seedfund.nsf.gov/what-we-fund/). We cannot say what, if anything, NSF lists
under this topic beyond the text quoted above.

NSF's PDF marked "For proposals due in 2023"
(https://seedfund.nsf.gov/assets/files/applicants/combined-topics.pdf) predates this
topic name — its topic list (page 2) has no "Super Intelligence" topic, only
"Artificial Intelligence (AI)" (page 7). We found nothing from NSF mapping that
PDF's AI sub-topics to the current Super Intelligence Applications topic, so we do
not use them here.

## Funded comparables

NSF's award records do not state which Seed Fund topic an award was submitted under;
the mapping to this topic is our judgment.

| Award | Title | Awardee (state) | Award date | Amount | Why comparable |
|---|---|---|---|---|---|
| [2537722](https://api.nsf.gov/services/v1/awards.json?id=2537722) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Agentic Artificial Intelligence System | Reachamy Inc. (DE) | 08/11/2026 | $304,950 | Its abstract describes "bounded autonomous agents operating within transparent, explainable frameworks" with "decision protocols with built-in auditability" — bounded, auditable autonomous agents, which is the same shape of claim **agentproof** would need to make. |
| [2507879](https://api.nsf.gov/services/v1/awards.json?id=2507879) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I:  Revolutionizing Enterprise Processes with Automated Logical Reasoning Across Unstructured Data | Across AI, Inc (CA) | 06/20/2025 | $305,000 | Its abstract introduces "a hybrid approach that combines structured algorithmic workflows with advanced AI models, ensuring complex multi-step tasks are completed with high accuracy, transparency, and explainability" because "existing AI solutions often produce unreliable or inconsistent results" — a structured-workflow-plus-LLM reliability framing, the same category **agentproof** sits in. |
| [2528099](https://api.nsf.gov/services/v1/awards.json?id=2528099) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Efficient 3D Body Reconstruction and Physics-Based Garment Simulation for Consumer-Facing Virtual Try-On | Digi-Clone Ltd (GA) | 08/04/2025 | $304,888 | Its abstract builds "a realistic 3D model of themselves, generated from smartphone photos" — 3D body reconstruction from a few handheld-phone images, which is only a loose analogue to **streetball**'s single-phone, multi-player tracking (different subject, same "reconstruct 3D state from casual phone footage" shape). |

## Fit for our candidate projects

This is our assessment, not NSF's; see `docs/RESEARCH.md` section 4 for the full
write-up ([../RESEARCH.md](../RESEARCH.md)).

- **agentproof** (runtime verification of autonomous AI agents) fits here if framed
  as *applying* SI methods to a new problem (agent oversight) rather than as a new
  SI method itself — the latter would belong under Super Intelligence Fundamentals
  instead (see [super-intelligence-fundamentals.md](super-intelligence-fundamentals.md)).
- **streetball** (single-phone, uncalibrated multi-player tracking) is a weaker fit
  here: `docs/RESEARCH.md` section 4 flags it as weak on broader impact unless framed
  around youth or underserved courts, and we could not find a direct NSF comparable —
  see Gaps below.

## Gaps and caveats

- NSF's sub-topic list for this page could not be retrieved, so we do not know what
  sub-topics (if any) NSF lists here.
- For the **streetball** angle specifically: an NSF Awards API keyword search —
  keywords `(sports OR athletes OR basketball)`, `fundProgramName="SBIR Phase I"`,
  `dateStart=01/01/2023`, fetched 2026-12-22 — returned six awards (`totalCount`
  6): 2604938, 2537730, 2507259, 2430370, 2304353, 2302195. URL:
  https://api.nsf.gov/services/v1/awards.json?fundProgramName=%22SBIR+Phase+I%22&rpp=25&offset=0&keyword=%28sports+OR+athletes+OR+basketball%29&dateStart=01%2F01%2F2023
  None of these six has a title about parking, video or player tracking. This
  search found no confirmed NSF precedent for a sports-video-tracking Phase I
  award under any topic.
- The 2528099 comparable above is a loose analogue (garment/body reconstruction, not
  sports tracking) — treat it as showing the "3D reconstruction from phone video" R&D
  pattern is fundable, not as a direct precedent for streetball's subject matter.

## Sources

- https://seedfund.nsf.gov/topics/super-intelligence-a/
- https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- https://seedfund.nsf.gov/what-we-fund/
- https://seedfund.nsf.gov/assets/files/applicants/combined-topics.pdf
- https://api.nsf.gov/services/v1/awards.json?fundProgramName=%22SBIR+Phase+I%22&rpp=25&offset=0&keyword=%28sports+OR+athletes+OR+basketball%29&dateStart=01%2F01%2F2023
- [../data/sbir-phase1-ai-software-2025-2026.json](../data/sbir-phase1-ai-software-2025-2026.json)
- [../RESEARCH.md](../RESEARCH.md) (section 4)
