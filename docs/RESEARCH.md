# NSF SBIR/STTR ("America's Seed Fund") — research, 2026-12-17

Source: https://seedfund.nsf.gov/what-we-fund/ + topic pages + NSF 26-510 solicitation + NSF Awards API.
Raw data: /home/jordan/.hermes/cache/scratch/nsf/{topics.json,awards_2024plus.json}

## 1. The program, in short

- Non-dilutive grant (no equity). Phase I: up to $305,000, 6-18 months (proof of concept).
  Phase II: up to $1,250,000, 24 months. Fast-Track: up to $1,555,000. Phase IIB: up to $500k with 1:2 match.
- Reauthorized April 2026 through Sept 30, 2031 (it had lapsed Oct 2025). Current solicitation: NSF 26-510
  (+ 26-511, a $40M scientific-instrumentation pilot). About $250M this cycle.
- Full-proposal deadlines: first Wednesday of March / July / November. NEXT = March 4, 2027, then ~July 7, 2027.
- Gate: a Project Pitch is REQUIRED first. Response takes 1-2 months. An invitation is good for the next
  two deadlines. To make March 4 a pitch has to go in about now (by early January at the latest).

### Hard limits that shape the strategy
- 2 Project Pitches per company per 12 months, only 1 under review at a time, max 3 pitches total for the same project.
  => We can RESEARCH every angle, but we can only PITCH two a year per company. Pick the best two.
- Needs a real US small business (<500 employees, >=50% owned by US citizens/permanent residents) with a SAM.gov UEI
  (free, takes days to weeks) before the pitch is submitted.
- The PI (tech lead) must be employed by the company at least 20 hrs/week and spend >=173 hrs per 6 months on it.
  No degree required. For SBIR, the PI's primary employment has to be with the company (the 51% rule).
- All work, including contractors, must be done in the US.
- STTR variant: needs a university/research-institution partner doing >=30% of the work. Unlocks hardware/lab topics.

### What gets rejected (returned without review)
- Incremental product development, "straightforward engineering", testing existing products,
  market research / sales, basic research with no market, clinical trials, Schedule I substances.
- Translation: a CRUD web app or marketplace does NOT qualify. There has to be a real unsolved technical problem
  where the answer is unknown at the start, with measurable technical objectives.

### Pitch format (4 text sections)
1. Technology Innovation (3,500 chars)  2. Technical Objectives & Challenges (3,500)
3. Market Opportunity (1,750)  4. Company & Team (1,750)
Scored on: technical innovation (high-risk R&D), broader impacts, commercial potential, defensibility, team.

## 2. The 29 topic areas, sorted by fit for us (software/AI team, GPUs, no lab)

### A. Strong fit: pure software/AI, buildable with our own stack
| Topic | Subtopics worth targeting |
|---|---|
| Super Intelligence Applications | AI for small business, resilience, manufacturing; tools that help deploy AI |
| Super Intelligence Fundamentals | new methods (reliability, verification, efficiency of AI systems) |
| Advanced Systems for Scalable Analytics | learning from dynamic environments; decision support; data/knowledge mgmt; visualization |
| Cybersecurity & Authentication | data privacy/integrity; secure machine-to-machine comms; personal auth (deepfake/voice) |
| Environmental Technologies | Digital ecosystem for the environment; Measurement; Resiliency |
| Learning & Cognition Technologies | adaptive learning / tutoring (needs learning-science rigor) |
| Human-Computer Interaction | novel interaction tech (they want peer-reviewed grounding) |
| Digital Health | SI in healthcare, workflow/economics, mental/behavioral health (software only, no sensors) |
| Cloud & HPC | edge computing, resource mgmt, energy efficiency, perf monitoring |
| Mobility | transportation systems, routing, parking, traffic |

### B. Possible, but needs hardware and/or a university partner (STTR)
Robotics, AR/VR/MR, Wireless, Instrumentation & Hardware Systems, Scientific Instrumentation (26-511 pilot),
Agricultural Tech, Power Management (smart-grid software side), Energy (data/efficiency side), Medical Devices
(Software as a Medical Device; regulated, so slow), Space (data & comms only).

### C. Out of reach without a lab / domain PhD
Advanced Manufacturing, Advanced Materials, Biological Tech, Biomedical Tech, Chemical Tech, Pharmaceutical,
Photonics, Semiconductors, Quantum, Space hardware. Don't spend pitches here.

## 3. What NSF actually funded recently (Phase I, 2024-2026, 1,112 awards via NSF API)
Software/AI comparables that show the bar:
- 2026 "Deep Learning Framework for Mapping Flood Extent from Unstructured Photos" (ISeeChange, LA)
- 2026 "AI-enabled Affordable and Autonomous Road Condition Assessment System" (PAVEX, IN)
- 2026 "Agentic Artificial Intelligence System" (Reachamy, DE)
- 2025 "Counteracting Social Engineering Attacks with Honeypot LLM Chatbots" (BeeSafe Labs, CA)
- 2025 "Improving the reliability of the US energy grid by predicting transformer failures" (CA, STTR)
- 2025 "Adaptive Phonetic Analysis for Personalized Dyslexia Reading Support" (PA)
- 2025 "Scalable AI-Enabled Automated Pricing Tool for Service Industries"
- 2025 "Automated Semantic Tagging for Tracking High-Impact Financial Flows"
- 32 Florida Phase I awards in this window (e.g. microbial flood barrier for coastal communities).
Nearly all awards are about $305k. Software wins are framed as a NEW METHOD with a measurable hypothesis,
not as a product.

## 4. Candidate pitch concepts (mapped to what we already have)

1. ROADWATCH: flood and road-hazard detection from public DOT cameras  [Environmental/Resiliency; alt: Analytics]
   Asset: FL511 camera ingestion work (we know ~60% of Miami-Dade image URLs 404 — real-world messiness).
   Unsolved R&D: detecting street flooding, debris and blockages from thousands of uncalibrated, low-res,
   intermittently dead cameras, night/rain, with almost no labels -> self-supervised per-camera baselines +
   change detection + cross-camera fusion with water-level/rain gauges. Target: >=85% flood-event recall at
   <5% false alarms on held-out storms.
   Customers: county emergency management, FDOT/state DOTs, insurers, logistics/fleet routing.
   Comparables funded in 2026 (ISeeChange, PAVEX), so the topic is live. Florida angle is strong.
   NOTE: gods-eye-view is a fork of bilawalsidhu's open-source repo, so it can't be claimed as our IP.
   Any pitch has to rest on our own new pipeline and models.

2. AGENTPROOF: runtime verification of autonomous AI agents  [SI Fundamentals/Applications; alt: Cybersecurity]
   Asset: we run a multi-agent fleet daily and fight exactly these failures (fabricated "done" reports,
   silent stalls, leaked secrets, prompt injection through tool output).
   Unsolved R&D: automatically checking an agent's claims against independent evidence (artifacts, URLs,
   test output) and catching injected instructions before they act. Hypothesis: a claim-evidence graph
   cuts undetected false-completion rate by >=80% with <10% overhead.
   Market: every company deploying agents. Risk: crowded space (LangSmith, guardrail vendors); the pitch needs
   a sharp, defensible technical core rather than "observability dashboard".

3. COURTVISION: single-phone, uncalibrated multi-player tracking + event recognition  [HCI / Other; alt: SI Apps]
   Asset: streetball repo (YOLO + tracking + event engine, M0 verified on the GTX 1060).
   R&D: 3D reconstruction + identity persistence from one handheld phone, occlusion-heavy pickup games.
   Weaker on broader impact unless framed for youth/rec leagues, PE programs or underserved courts.

4. SHIELD-SMB: prompt-injection and deepfake-voice defense for small businesses  [Cybersecurity]
   R&D: detecting cloned-voice and LLM-driven social-engineering calls in real time on cheap hardware.
   Comparable: BeeSafe honeypot-LLM award (2025).

5. PARKSENSE: predicting curb/parking availability from sparse, mixed signals  [Mobility; alt: Analytics]
   Asset: parkmore (scaffold only). R&D: availability prediction with no installed sensors, using camera,
   event and payment data. Only qualifies if the prediction method is the innovation, not the app.

Not SBIR material as-is (incremental software / weak broader impact): car_rentals, daycare-hub, lot-sales,
trading_bot, bet-pilot, ads-pilot, viral-content, tax-liens, snap-eats. A couple could be re-framed
(tax-liens -> municipal fiscal-distress decision support) but they'd be long shots.

## 5. Recommended plan
- Entity first: which company is the applicant? It needs a SAM.gov UEI before pitching (and SBIR
  Company Registry + Research.gov later). Start this now; SAM can take weeks.
- Pitch #1 now (target the March 4, 2027 deadline): ROADWATCH. Clearest R&D risk, live topic, strong broader impact.
- Pitch #2 after #1 gets an answer (~Feb), for the July 2027 deadline: AGENTPROOF or SHIELD-SMB.
- Every concept still gets a research brief + a small feasibility spike (prior art, data access, a baseline
  model) so the pitch can cite preliminary results. That's where the "many angles" work goes.
