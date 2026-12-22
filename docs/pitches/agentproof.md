# agentproof: Project Pitch draft

> **Status:** draft, not submitted. Last checked 2026-12-22.
> **Applicant / PI:** TBD (Jordan).
> **Likely topic:** Super Intelligence Fundamentals, with Cybersecurity & Authentication as the
> alternate (see `docs/RESEARCH.md` §4) -- Jordan to confirm.

## Character counts

| Section | Count | Limit | Remaining |
|---|---|---|---|
| Technology Innovation | 3,495 | 3,500 | 5 |
| Technical Objectives & Challenges | 3,224 | 3,500 | 276 |
| Market Opportunity | 1,432 | 1,750 | 318 |
| Company & Team | 774 | 1,750 | 976 |

## Technology Innovation

**Problem.** AI agents can report a task as "done" when it is not. In tau2-bench's
single-control domains, false success accounted for 45-48% of all observed failures, versus only
3% in the dual-control telecom domain [1]. No LLM-judge configuration in that study exceeded 0.65
AUROC at catching these false completions on tau2-bench, while a lightweight TF-IDF text
classifier reached 0.83 AUROC there and 0.95 on AppWorld [1]. Separately, quiet (non-erroring)
tool failures produced a false "success" report in 120 of 120 cases, versus 0 of 120 when the same
failure surfaced visibly to the agent -- though that result covers one local model and the authors
call it "not a production failure rate" [2].

**Prior art.** Evidence-carrying termination cuts unsupported terminations to 0/66 vs 40/66
[3]. Tool receipts catch 91% of injected faults at 4% false positives and 12ms latency, and also
re-fetch cited URLs for some agents [4]. Evidence-first verification scores 0.96 F1 on PA100 with
its best reported model [5]. Proof-or-Stop cuts failure amplification from 31/1,800 to 2/1,800
cells versus a compute-budgeted naive loop [6]. Claim-to-evidence trace graphs have been proposed
for reviewing completed sessions [7]. Neither a claim-evidence graph nor evidence re-fetching is
new on its own.

**The gap these leave open.** Several of these state limits on evidence trust. Evidence-carrying
termination certifies trace support, "not external truth, safety, or alignment" [3]. With tool
receipts, if a tool returns incorrect data, "the receipt will be valid but the underlying data
will be wrong" [4]. Evidence-first verification warns text aimed at the verifier "can still
mislead model-based checks" [5]. Proof-or-Stop does not defeat a compromised runner [6]. LEDGER
treats its graph as an audit aid, not a source of truth [7]. Separately, ARGUS uses a provenance
graph to gate agent actions [15]. In the work we reviewed, we did not
find one trust model evaluated for both completion claims and action authorization.

**Our innovation: one trust label gates both completion and action.** Every completion claim an
agent makes must link to evidence gathered *independently of the agent* -- artifacts re-hashed,
URLs re-fetched, tests re-run, not re-read from the agent's own transcript. Every evidence node
carries provenance and a trust label describing who or what produced it and how it was verified.
That same trust label also gates whether content from that source may authorize a tool call, so
one mechanism is intended to cover both wrong or stale evidence and injected instructions.

**Hypothesis (unproven).** Relative to accepting the agent's own self-report of completion, the
claim-evidence graph cuts the rate of undetected false completions by >=80%, with <10% added
latency and token cost, including when some evidence is stale, incomplete, or adversarial. This has
not been measured; it is the hypothesis Phase I would test. Because rejecting every completion
would trivially meet the reduction target, we will report the false-block rate (valid completions
rejected) and task utility alongside it. A reduction achieved by blocking valid work does not count
as success.

**Why it could fail.** Many real claims have no cheap independent check, forcing either silent
acceptance or a catch-all "unverified" verdict that undercuts the approach's value. Trust labels
could also be too strict, blocking legitimate evidence and work, trading false completions for
false blocks.

## Technical Objectives & Challenges

**O1 -- Benchmark and baselines.** Method: build a labeled corpus of agent runs with injected
faults (wrong tool outputs, silently failed actions, stale or adversarial evidence) alongside clean
runs, and measure each candidate's ability to separate true from false completions. Baselines:
accepting the agent's self-report; an LLM-as-judge; a lightweight TF-IDF-style text classifier,
which [1] found outperforms LLM judges on the same tasks; and an evidence gate in the style of
evidence-carrying termination's trace-support check [3]. Target: a labeled benchmark large enough
to separate these four baselines with statistical confidence, covering quiet tool failures [2] and
false success [1], plus wrong-output, stale-evidence and adversarial-evidence faults that we will
add. Challenge: fault injection that is too easy or too unrealistic misstates real-world
difficulty. Mitigation: calibrate fault severity against the failure patterns reported in [1] and
[2], and have an independent reviewer sanity-check a sample of injected-fault runs against clean
runs.

**O2 -- Claim extraction and evidence binding.** Method: extract discrete completion claims from
agent output and bind each to evidence gathered independently of the agent -- re-hashed artifacts,
re-fetched URLs, re-run tests -- recording a provenance and trust label on every evidence node.
Target: reach the proposed >=80% reduction in undetected false completions, measured against
accepting the agent's self-report, on held-out tasks from the O1 benchmark, reporting false-block
rate and task utility alongside. Challenge: many claims
are vague, subjective, or have no cheap independent check (e.g., "the output will satisfy the
user"). Mitigation: an explicit "unverified" verdict for such claims, never a silent pass, so the
system's coverage limits stay visible to whoever is relying on it rather than hidden inside an
optimistic default.

**O3 -- Injection blocking before action.** Method: evaluate whether the same trust-labeled
evidence graph blocks attacker-injected instructions from authorizing a tool call before it
executes, using AgentDojo's 97 tasks and 629 security test cases [8], plus adversarial text aimed
specifically at the verifier, a risk noted for model-based checks [5]. Target: report block rate
alongside task utility, since CaMeL -- a design-level injection defense -- already shows a utility cost
from injection defenses (77% of AgentDojo tasks solved "with provable security," versus 84% for an
undefended system) [9]. Challenge: over-blocking degrades legitimate task completion. Mitigation:
report both metrics together rather than optimizing block rate alone.

**O4 -- Overhead.** Method: hold added latency and token cost under the proposed <10% target using
risk-tiered checks (cheap checks first, expensive ones reserved for high-stakes claims), caching of
re-fetched and re-hashed evidence, and parallel verification of independent claims. Challenge:
thorough evidence gathering is inherently slower than trusting a self-report. Mitigation: tier
checks by claim risk and cache aggressively.

Beyond the >=80% and <10% hypothesis, numeric targets, including a false-block ceiling, will be
set from O1 baseline results.

## Market Opportunity

**Customers.** Companies deploying autonomous AI agents, starting with software and operations
teams that run agents unattended rather than with a human reviewing every step. In a Gartner survey
of CIOs and technology executives, 37% reported having deployed AI agents and another 34% planned
to within 12 months [11]. Gartner also forecasts that over 40% of agentic AI projects will be
canceled by the end of 2027, citing costs, unclear business value, or inadequate risk controls
[10]. We read this as demand for agents outpacing the controls needed to run them unattended.

**Crowded space.** LangSmith's online evaluators score sampled production runs and traces, and its
advanced code evaluators can make network requests [12]. Lakera's Guard API (Check Point) offers
real-time detection of prompt attacks, data leakage, content violations, and off-policy agent
behavior, including on tool calls and responses [13]. Guardrails AI's Hub lists validators covering
prompt injection and hallucination checks [14]. The product pages we reviewed do not describe
independent, re-gathered evidence binding plus a pre-action gate as a built-in function --
LangSmith's network-capable evaluators mean a customer could build something adjacent there.

**Differentiation.** We compete on the technical core -- independent evidence collection plus a gate
that blocks action before it happens -- not on a dashboard or a sampled-trace scorer.

## Company & Team

**Applicant company:** TBD (Jordan). **UEI:** TBD (Jordan). **PI:** TBD (Jordan).

**Operational experience.** We run a multi-agent fleet daily and encounter the failures this pitch
targets: fabricated "done" reports, silent stalls, and prompt injection through tool output. This
is operational experience, not a measured dataset.

**Expertise needed.** The work spans agent-system design, applied NLP for claim extraction,
adversarial security evaluation (prompt injection specifically), and benchmark construction. Gaps,
most likely in security-evaluation methodology, would be filled by a US-based contractor or
advisor. The PI will be at least 51% employed by the company [16], and all funded work, including
contractors' work, will take place in the United States [17].

## References

1. Advani, "From Confident Closing to Silent Failure," June 1, 2026. https://arxiv.org/abs/2606.09863 (accessed 2026-12-22)
2. Wang et al., "False Completion After Failed Tool Actions," December 5, 2026. https://arxiv.org/abs/2612.08482 (accessed 2026-12-22)
3. Liu, "When May an Agent Stop? Evidence-Carrying Termination," August 22, 2026. https://arxiv.org/abs/2608.23623 (accessed 2026-12-22)
4. Basu, "Tool Receipts, Not Zero-Knowledge Proofs," March 9, 2026. https://arxiv.org/html/2603.10060v1 (accessed 2026-12-22)
5. Sanayei et al., "Evidence-First Agentic Verification," October 13, 2026. https://arxiv.org/html/2610.17724v1 (accessed 2026-12-22)
6. Huang et al., "Proof-or-Stop," July 16, 2026. https://arxiv.org/abs/2607.14890 (accessed 2026-12-22)
7. Kim et al., "LEDGER: Claim-to-Evidence Trace Graphs," August 19, 2026. https://arxiv.org/abs/2608.18398 (accessed 2026-12-22)
8. Debenedetti et al., "AgentDojo," 2024. https://arxiv.org/abs/2406.13352 (accessed 2026-12-22)
9. Debenedetti et al., "CaMeL," 2025. https://arxiv.org/abs/2503.18813 (accessed 2026-12-22)
10. Gartner, "Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027," June 25, 2025 (direct fetch returned 403; figures confirmed by search summary only). https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027 (accessed 2026-12-22)
11. Gartner, "CIO Planning for 2027: How to Close the AI Ambition Gap," August 31, 2026 (direct fetch returned 403; figures corroborated by https://www.stanventures.com/news/ai-agent-adoption-doubled-in-a-year-says-gartner-report-7843/). https://www.gartner.com/en/articles/cio-planning-for-2027 (accessed 2026-12-22)
12. LangChain, "LangSmith Online Evaluations (Code)." https://docs.langchain.com/langsmith/online-evaluations-code (accessed 2026-12-22)
13. Lakera / Check Point, "AI Guardrails documentation." https://docs.lakera.ai/guard (accessed 2026-12-22)
14. Guardrails AI, "Guardrails Hub." https://guardrailsai.com/hub (accessed 2026-12-22)
15. Weng et al., "ARGUS: Defending LLM Agents Against Context-Aware Prompt Injection," May 5, 2026. https://arxiv.org/abs/2605.03378 (accessed 2026-12-22)
16. NSF 26-510, Section IV. https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation (accessed 2026-12-22)
17. NSF, "Get Started." https://seedfund.nsf.gov/apply/get-started/ (accessed 2026-12-22)

## Open items for Jordan (not part of the pitch)

- Applicant entity, UEI, and officer certification (required for any pitch submitted since
  November 30, 2026) -- see `docs/RESEARCH.md` and https://seedfund.nsf.gov/critical-information/.
- PI eligibility: confirm who would be the >=20hrs/week, 51%-employed PI.
- Topic choice: Super Intelligence Fundamentals vs. Cybersecurity & Authentication.
- Confirm or revise every proposed target in Technical Objectives & Challenges (the >=80% /
  <10% hypothesis is Jordan's call to keep, soften, or drop; all other numbers there are proposed,
  not committed).
- No preliminary data exists yet for agentproof -- all performance numbers in this draft are
  targets, not results.
- Prior-art overlap ([3]-[7] and [15]) was read from abstracts/HTML extracts only, not in full;
  review the full text before submission in case the gap claimed here is narrower than it looks.
- Pitch slot order: RESEARCH.md recommends ROADWATCH first and agentproof second, for the next
  available cycle after that -- confirm this is still the plan.
- Recheck NSF's "other upcoming changes to the Project Pitch" mentioned alongside the UEI/
  certification rule before submitting.
- Confirm the daily multi-agent fleet statement before submission. Its only source is
  `docs/RESEARCH.md` §4.
- No team members, partners or customers are named; supply any that exist.
- Set a false-block ceiling, or confirm it waits for O1 baselines.
- Open [10] and [11] in a browser, because Gartner blocked automated fetches.
- [15] was checked from its abstract only. Do a fuller prior-art search on combined provenance and
  authorization work before submission.
