# Super Intelligence Fundamentals

Last checked: 2026-12-22. Topic page: https://seedfund.nsf.gov/topics/super-intelligence-f/

NSF 26-510 itself does not contain topic descriptions — it says the SBIR/STTR programs
"fund across nearly all technology areas and market sectors; the programs do not
solicit specific technologies"
(https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation).
The topic text below is from NSF's topic page, not the solicitation. Phase I awards
are "up to $305,000 in R&D funding intended to support projects for 6-18 months"
(same solicitation URL).

## What NSF funds

"Project Pitches and proposals that are a good fit for the SF topic are those that
describe fundamental advances." (https://seedfund.nsf.gov/topics/super-intelligence-f/)

By contrast, "Project Pitches and proposals that describe the application of known
Super Intelligence (SI) methods are not a good fit" — the page says these belong
under Super Intelligence Applications and will be moved there.
(https://seedfund.nsf.gov/topics/super-intelligence-f/; see
[super-intelligence-applications.md](super-intelligence-applications.md))

**Sub-topics** (https://seedfund.nsf.gov/topics/super-intelligence-f/):
1. Energy & Thermodynamics
2. Data & Physical Scaling Limits
3. Intelligence and Reasoning
4. The Edge & Real-World Execution Bottlenecks
5. Security, Trust, Sovereignty

From sub-topic 5 (Security, Trust, Sovereignty):
- "Traditional cybersecurity cannot firewall against all attacks (e.g., a semantic
  prompt injection)." (https://seedfund.nsf.gov/topics/super-intelligence-f/)
- "Models to filter out adversarial prompt injections, toxic inputs, and unsafe
  downstream actions." (https://seedfund.nsf.gov/topics/super-intelligence-f/)
- "Treating SI agents like untrusted insiders - continuously verifying their
  identities." (https://seedfund.nsf.gov/topics/super-intelligence-f/)

## Funded comparables

NSF's award records do not state which Seed Fund topic an award was submitted under;
the mapping to this topic is our judgment.

| Award | Title | Awardee (state) | Award date | Amount | Why comparable |
|---|---|---|---|---|---|
| [2505703](https://api.nsf.gov/services/v1/awards.json?id=2505703) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Cloud-Based Platform for Comprehensive AI Robustness Assessment with Dual Optimization for Accuracy and Robustness | Pangea LLC (TN) | 08/04/2025 | $304,997 | Black-box robustness assessment via manifold curvature estimation — a new fundamental method for evaluating AI reliability, not an application of an existing one. |
| [2451320](https://api.nsf.gov/services/v1/awards.json?id=2451320) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I:  Two-stage Causal AI modeling for Causally-Aware, Edge-Deployable Healthcare AI | Causalit LLC (OR) | 04/30/2025 | $304,929 | Formal causal logic for traceable decisions — a new reasoning method aimed at making AI decisions auditable, close to the verification problem **agentproof** targets. |
| [2527080](https://api.nsf.gov/services/v1/awards.json?id=2527080) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Decentralized Artificial Intelligence (AI) Computing Operating System for Accessible and Cost-Effective AI | Yotta Labs Inc (WA) | 09/04/2025 | $296,736 | Includes prediction-guided computation verification as part of a decentralized compute OS — a verification mechanism baked into infrastructure, the same genre of fundamental trust/verification work as sub-topic 5 above. |

## Fit for our candidate projects

This is our assessment, not NSF's; see `docs/RESEARCH.md` section 4 for the full
write-up ([../RESEARCH.md](../RESEARCH.md)).

- **agentproof** (runtime verification of autonomous AI agents: checking an agent's
  claims against independent evidence and catching injected instructions) is the
  primary fit here, under sub-topic 5 (Security, Trust, Sovereignty). Per the quotes
  above, it needs to be pitched as a *new* verification method — a pitch that only
  applies known SI methods would get moved to Super Intelligence Applications instead
  (see [super-intelligence-applications.md](super-intelligence-applications.md)).
  `docs/RESEARCH.md` section 4's hypothesis for agentproof — a claim-evidence graph
  cutting the undetected false-completion rate by at least 80% with under 10%
  overhead — is an unproven goal, not a demonstrated result.

## Gaps and caveats

- We found no comparable in the snapshot or in RESEARCH that cites prompt-injection
  defense or agent-as-untrusted-insider verification directly; the three comparables
  above are adjacent (robustness, causal traceability, computation verification), not
  a direct match to sub-topic 5's semantic-prompt-injection framing.
- `docs/RESEARCH.md` section 4 also flags agentproof's pitch as needing a sharp,
  defensible technical core; we do not restate its competitor or market notes here.

## Sources

- https://seedfund.nsf.gov/topics/super-intelligence-f/
- https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- https://seedfund.nsf.gov/what-we-fund/
- [../data/sbir-phase1-ai-software-2025-2026.json](../data/sbir-phase1-ai-software-2025-2026.json)
- [../RESEARCH.md](../RESEARCH.md) (section 4)
