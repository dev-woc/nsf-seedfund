# Edge-AI Compression for Disaster-Response Triage

Status: candidate angle, drafted 2026-12-17. Not yet pitched. No company/PI assigned.

## The idea
Run compressed AI models (quantization/pruning/distillation) directly on field edge
devices (cameras, drones, gateways) so disaster-response triage decisions (what's
flooded, what's blocked, who/what needs urgent attention) happen locally — without
depending on intact terrestrial networks. Only small, prioritized triage outputs then
go out over whatever constrained backhaul is available (e.g. Starlink, LoRa, cellular
fallback), instead of streaming raw sensor/video data.

## Why this, why now (precedent — cited)
- NSF Award #2104298, "SBIR Phase I: Enabling Real-Time AI on End Devices through
  Compression-Compilation Co-Design" (CoCoPIE XGen) — $254,700, funded exactly this
  class of problem (model compression + compilation co-design for end devices like
  drones/phones), confirming NSF funds edge-AI-compression as a real open technical
  problem, not just engineering.
  https://www.nsf.gov/awardsearch/showAward?AWD_ID=2104298&HistoricalAwards=false
- SBIR.gov open topic "Field-Friendly Artificial Intelligence and Machine Learning
  Systems" (opens Dec 2, 2026, closes Jan 6, 2027) — DoD/other agency topic explicitly
  targeting compute-constrained, field-deployed AI; signals broader federal appetite
  for this niche beyond NSF. https://www.sbir.gov/topics (search "Field-Friendly AI")
- Resilitix AI (NSF-2335269) — NSF-funded disaster-resilience situational-awareness
  platform (Hurricane Beryl relief), shows NSF funds disaster-response AI software
  generally, but their angle is cloud-side data fusion, not edge compression under
  bandwidth loss — this is the gap we'd target.
  https://seedfund.nsf.gov/showcase/news/
- "Orbital Wildfire Resilience" (SBIR Phase II, $649,864) pairs onboard AI compression
  with downlink-constrained comms (small satellite) — same pattern we'd apply
  terrestrially with Starlink as backhaul. https://www.sbir.gov/portfolio/1676557

## Fit to NSF topic areas
- Primary: **Environmental Technologies — Resiliency (ET)** (per our RESEARCH.md topic map)
- Secondary: **Super Intelligence Fundamentals** (model efficiency/compression is a
  core SI-Fundamentals subtopic) or **Cloud & HPC — edge computing**

## Unproven technical hypothesis (what NSF needs to see)
Not yet finalized — draft form:
"Can an adaptive compression + prioritized-transmission scheme sustain triage-grade
accuracy and latency for [flood/road-hazard] detection when operating on edge hardware
under (a) degraded local compute budgets and (b) variable-latency, bandwidth-capped
satellite backhaul (e.g. Starlink), compared to today's cloud-dependent pipelines?"
Needs measurable targets before a pitch: target compression ratio, target latency
under X kbps/Y ms jitter, target accuracy retention vs. uncompressed baseline.

## Relationship to existing candidate projects
- **roadwatch** (flood/road-hazard detection from DOT cameras) is the natural host —
  this could be roadwatch's bandwidth-resilience angle rather than a brand-new project.
  Needs roadwatch agent's input on whether their current pipeline already assumes
  reliable connectivity (likely yes) and what the compression gap actually looks like
  for their camera feeds.
- Starlink is the backhaul assumption, not the IP — the fundable claim is the
  compression/scheduling scheme, not "we used satellite internet."

## Open questions before this becomes a real pitch draft
1. Confirm with roadwatch agent: current network/bandwidth assumptions, any existing
   edge-inference code to build on.
2. Pick specific measurable targets (compression ratio, latency, accuracy floor).
3. Decide: new project, or a track inside roadwatch (like streetball/parkmore are
   tracks inside existing projects)?

Next step: ping roadwatch agent for their take, then size this against the other two
pitch slots we have for the March 2027 deadline.
