# Cybersecurity and Authentication

Last checked: 2026-12-22. Topic page: https://seedfund.nsf.gov/topics/cybersecurity-authentication/

NSF 26-510 itself does not contain topic descriptions — it says the SBIR/STTR programs
"fund across nearly all technology areas and market sectors; the programs do not
solicit specific technologies"
(https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation).
The topic text below is from NSF's topic page, not the solicitation. Phase I awards
are "up to $305,000 in R&D funding intended to support projects for 6-18 months"
(same solicitation URL).

## What NSF funds

The page scopes the topic as "innovations related to the security and integrity of
data and data processing" and "the authentication of people and devices."
(https://seedfund.nsf.gov/topics/cybersecurity-authentication/)

It also says "all proposals with technical innovation and significant commercial
potential are welcome." (https://seedfund.nsf.gov/topics/cybersecurity-authentication/)

**Sub-topics** (https://seedfund.nsf.gov/topics/cybersecurity-authentication/):
1. Computation on Encrypted Data
2. Cryptography, including Post-quantum Cryptography
3. Data Privacy and Integrity
4. Device Authentication
5. Distributed Ledger
6. Encryption, including Homomorphic Encryption
7. Network and Device Security
8. Personal Authentication
9. Secure and Trusted Computing
10. Secure Machine-to-Machine Communication
11. Security of Cloud and High Performance Computing (HPC) Platforms
12. Other Cybersecurity and Authentication Technologies

## Funded comparables

NSF's award records do not state which Seed Fund topic an award was submitted under;
the mapping to this topic is our judgment.

| Award | Title | Awardee (state) | Award date | Amount | Why comparable |
|---|---|---|---|---|---|
| [2451800](https://api.nsf.gov/services/v1/awards.json?id=2451800) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Counteracting Social Engineering Attacks with Honeypot LLM Chatbots | BeeSafe Labs, LLC (CA) | 05/22/2025 | $305,000 | Its abstract targets "social engineering cyber-attacks, which manipulate trust to ... defraud millions of Americans" using honeypot LLM chatbots — the closest match to **shield-smb**'s real-time social-engineering-call defense of any award we found. |
| [2528288](https://api.nsf.gov/services/v1/awards.json?id=2528288) ([snapshot](../data/sbir-phase1-ai-software-2025-2026.json)) | SBIR Phase I: Bridging Multi-Party Computation and Fully Homomorphic Encryption for Practical Data Security Solutions | Ciphersonic Labs Inc (MA) | 08/21/2025 | $303,174 | Combines multi-party computation with fully homomorphic encryption and "enables organizations to collaboratively analyze data in encrypted form" — falls squarely under sub-topics 1 and 6, showing the breadth NSF funds here even though it's not close to our own projects. |
| [2433062](https://api.nsf.gov/services/v1/awards.json?id=2433062) | SBIR Phase I: ReleaseChecker: Lastline Software Supply Chain Security via GPU-accelerated Binary Diffing | DeepBits Technology LLC (CA) | 08/20/2024 | $273,383 | Checks releases as "the final check before the software is released or deployed" — a software-supply-chain-security angle under sub-topic 7 (Network and Device Security), outside this snapshot window but still a real NSF precedent in this topic. |
| [2333126](https://api.nsf.gov/services/v1/awards.json?id=2333126) | SBIR Phase I: SaiFE: Trusted AI with Hardware Security Enforcement | MithrilAI Corp. (NC) | 02/14/2024 | $272,773 | Defends AI hardware from "side-channel and fault injection attacks" — closer to sub-topic 9 (Secure and Trusted Computing), and an older precedent (2024) than the rest of the table. |

## Fit for our candidate projects

This is our assessment, not NSF's; see `docs/RESEARCH.md` section 4 for the full
write-up ([../RESEARCH.md](../RESEARCH.md)).

- **shield-smb** (prompt-injection and deepfake-voice defense for small businesses)
  is the primary fit. `docs/RESEARCH.md` section 4 points to the BeeSafe honeypot-LLM
  award (2451800, above) as the closest comparable. Sub-topic 8 (Personal
  Authentication) is the likely home for the voice-clone-detection half of
  shield-smb's scope.
- **agentproof** (runtime verification of autonomous AI agents) is an alternate fit
  here, since catching injected instructions through tool output is also a
  cybersecurity problem, not only a Super Intelligence Fundamentals one — see
  [super-intelligence-fundamentals.md](super-intelligence-fundamentals.md).

## Gaps and caveats

- 2433062 and 2333126 are both older awards (2024) outside the
  `docs/data/sbir-phase1-ai-software-2025-2026.json` snapshot window (which starts
  01/01/2025); their facts here come from the NSF Awards API records linked in the
  table above, checked 2026-12-22, not from the snapshot.
- We found no NSF comparable specifically about deepfake-voice or cloned-voice
  detection; the BeeSafe award is the nearest analogue (social-engineering defense
  generally, via chatbot honeypots rather than voice-clone detection).

## Sources

- https://seedfund.nsf.gov/topics/cybersecurity-authentication/
- https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- https://seedfund.nsf.gov/what-we-fund/
- https://api.nsf.gov/services/v1/awards.json?id=2433062
- https://api.nsf.gov/services/v1/awards.json?id=2333126
- [../data/sbir-phase1-ai-software-2025-2026.json](../data/sbir-phase1-ai-software-2025-2026.json)
- [../RESEARCH.md](../RESEARCH.md) (section 4)
