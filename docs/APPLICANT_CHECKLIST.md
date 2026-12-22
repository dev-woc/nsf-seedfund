# Applicant checklist — SAM.gov, Research.gov, SBIR Company Registry

Last checked: 2026-12-22

> **Reference/checklist only. No account creation or registration is performed by this agent.**
> Jordan or an authorized company officer performs every step.

This doc separates two gates that the ticket treats as one: a **UEI** is needed before a
**pitch**; full **SAM registration**, **Research.gov** and the **SBIR Company Registry** are
needed before the **full proposal**. See also `docs/PRD.md` (scope) and `docs/DEADLINES.md`
(cycle deadlines + pitch-quota tracker, inline code only — no link, it isn't filed on this
branch yet).

## What is needed when

| Item | Before pitch | Before full proposal | Published turnaround | Source |
|---|---|---|---|---|
| UEI (SAM.gov) | Required | Required (as part of full SAM registration) | Free; a few days per the pitch page, up to 10 business days per SAM, weeks/months if details can't be verified, NSF suggests allowing up to a month | [pitch info](https://seedfund.nsf.gov/apply/project-pitch-information/), [SAM entity registration](https://sam.gov/entity-registration), [alpha SAM](https://alpha.sam.gov/entity-registration), [grants.gov](https://www.grants.gov/applicants/applicant-registration), [Research.gov how-to](https://seedfund.nsf.gov/how-to-submit/research/) |
| Company-officer certification | Required (self-certified by the submitter) | N/A | Immediate (self-certification) | [critical information](https://seedfund.nsf.gov/critical-information/) |
| Full SAM registration | Not required | Required, must be active with a valid UEI | NSF: 10-15 min to start, up to 3 weeks to complete, UEI validation can add delay | [solicitation eligibility](https://seedfund.nsf.gov/solicitation-eligibility/), [full proposal](https://seedfund.nsf.gov/apply/full-proposal/) |
| Research.gov | Not required | Required, active, company details matching SAM | Up to 48 hours | [solicitation eligibility](https://seedfund.nsf.gov/solicitation-eligibility/), [full proposal](https://seedfund.nsf.gov/apply/full-proposal/) |
| SBIR Company Registry | Not required | Required, active, company details matching SAM | Not published (open item below) | [solicitation eligibility](https://seedfund.nsf.gov/solicitation-eligibility/) |

## Step 0: Confirm eligibility

- [ ] Confirm the applicant is a small business located in the US with fewer than 500 employees. [source](https://seedfund.nsf.gov/apply/get-started/)
- [ ] Confirm the employee count includes affiliates, not just direct headcount. [source](https://seedfund.nsf.gov/solicitation-eligibility/)
- [ ] Confirm US-citizen/permanent-resident ownership of more than 50% (see note below on why "more than 50%", not exactly 50%). [source](https://www.law.cornell.edu/cfr/text/13/121.702)
- [ ] Confirm the company is not majority-owned by venture capital, hedge funds, or private equity, and is not a nonprofit. [source](https://seedfund.nsf.gov/solicitation-eligibility/)
- [ ] Confirm the PI meets the 51% primary-employment rule (see note below on why 51%, not 20 hrs/week). [source](https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation)
- [ ] Confirm the PI has a legal right to work for the company in the US, and that the project has one PI (SBIR: no co-PIs; STTR: one PI plus a co-PI from the partner research institution). [source](https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation)
- [ ] Confirm the PI can commit at least one month (173 hours) per six months of the project (Fast-Track: three months per six). No advanced degree is required. [source](https://seedfund.nsf.gov/apply/get-started/)
- [ ] Confirm all R&D, including work by consultants and contractors, will be performed in the US. [source](https://seedfund.nsf.gov/apply/get-started/)

### Where the sources differ

- **Ownership (R3):** "Get Started" says at least 50% owned by US citizens/permanent residents
  ([source](https://seedfund.nsf.gov/apply/get-started/)); the eligibility page says at least 51%
  owned and controlled ([source](https://seedfund.nsf.gov/solicitation-eligibility/)); the
  regulation says *more than 50%*, directly owned and controlled, tested at time of award, and
  that qualifying small businesses, tribes, ANCs and NHOs can also count as owners
  ([source](https://www.law.cornell.edu/cfr/text/13/121.702)). Plan for **more than 50%** —
  exactly 50% does not meet the regulation.
- **PI employment (R5):** "Get Started" says legally employed by the company at least 20
  hours/week ([source](https://seedfund.nsf.gov/apply/get-started/)); NSF 26-510 defines primary
  employment as at least 51% employed by the small business, assumes a 40-hour week, and treats
  more than 19.6 hours/week of outside employment as a conflict
  ([source](https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation)).
  Plan for the stricter **51% rule**: 51% of 40 hours is 20.4 hours/week. Primary employment is
  not required at the time the full proposal is submitted, but is required for the project's
  duration. [source](https://seedfund.nsf.gov/solicitation-eligibility/)
- **US-only work (R8):** the eligibility page states R&D must be performed in the US
  ([source](https://seedfund.nsf.gov/solicitation-eligibility/)); the Get Started page extends
  this to consultants and contractors ([source](https://seedfund.nsf.gov/apply/get-started/)).
  No place-of-performance statement was found in NSF 26-510 itself.

## Step 1: SAM.gov UEI and registration

- [ ] Gather entity data: legal business name, physical address (no PO box), date and state of incorporation, TIN, IRS consent, bank details for electronic funds transfer, and points of contact. [source](https://sam.gov/sites/default/files/2024-11/entity-checklist.pdf)
- [ ] Sign in to SAM.gov via Login.gov. [source](https://sam.gov/entity-registration)
- [ ] Choose a path: "Register Entity" (full registration, assigns a UEI) or "Get a Unique Entity ID" (UEI only — cannot be used to apply directly for federal awards). **Recommendation: do full registration from the start**, since a UEI-only record will have to be upgraded before a full proposal anyway. [source](https://sam.gov/entity-registration)
- [ ] For financial assistance (grants), only financial-assistance authority is needed, not contract authority; have bank account details ready; the "Financial Assistance Awards Only" path has four sections — Unique Entity ID, Core Data, Reps & Certs, Points of Contact. Confirm the exact field list against SAM's grants-only checklist section (not fully verified here — see Open items). [source](https://seedfund.nsf.gov/apply/full-proposal/), [source](https://sam.gov/sites/default/files/2024-11/entity-checklist.pdf)
- [ ] Submit the registration.
- [ ] Allow for turnaround: SAM itself cites up to 10 business days to become active, or weeks/months if details are missing or unverifiable; NSF cites 10-15 minutes to start and up to three weeks to complete, with possible UEI validation delays; NSF's Research.gov page suggests allowing up to a month. **Recommendation: plan for a month.** [source](https://alpha.sam.gov/entity-registration), [source](https://www.grants.gov/applicants/applicant-registration), [source](https://seedfund.nsf.gov/apply/full-proposal/), [source](https://seedfund.nsf.gov/how-to-submit/research/)
- [ ] Renew the registration every 365 days. [source](https://sam.gov/entity-registration)

## Step 2: Ready to pitch

- [ ] UEI is in hand (full registration or UEI-only is enough to pitch; full registration is still the recommendation from Step 1). [source](https://seedfund.nsf.gov/apply/project-pitch-information/)
- [ ] The person submitting the pitch certifies to being a company officer (required under a notice dated November 30, 2026, effective immediately). [source](https://seedfund.nsf.gov/critical-information/)
- [ ] Confirm SAM, Research.gov and the SBIR Company Registry are **not** required to submit a pitch (only the UEI and officer certification are) — this is our reading of the eligibility page together with the November 2026 notice, not an explicit statement from NSF. [source](https://seedfund.nsf.gov/solicitation-eligibility/), [source](https://seedfund.nsf.gov/critical-information/)
- [ ] Confirm the pitch quota: one pitch under review at a time, two per 12 months, three in total for the same project. [source](https://seedfund.nsf.gov/apply/project-pitch-information/)
- [ ] Pitch draft stays within NSF's per-section character limits (checked automatically by `scripts/check_pitch_limits.py` for anything under `docs/pitches/`).
- [ ] Before pitching, recheck the critical-information page for other changes — NSF mentioned a mid-December 2026 webinar on upcoming changes whose contents were not found during this research pass. [source](https://seedfund.nsf.gov/critical-information/)

## Step 3: Research.gov (before full proposal)

Can be started early, once SAM registration is complete — SAM must finish before entering a
proposal in Research.gov. [source](https://seedfund.nsf.gov/how-to-submit/required-registrations/)

- [ ] Have an NSF account and a completed SAM registration. [source](https://seedfund.nsf.gov/how-to-submit/research/)
- [ ] Sign in, then go to My Profile > Add a New Role > Add Organizational Role. [source](https://seedfund.nsf.gov/how-to-submit/research/)
- [ ] If the organization isn't found, register it and become its first Administrator; otherwise request a role under the existing organization. [source](https://seedfund.nsf.gov/how-to-submit/research/)
- [ ] Enter contact and organization details — these must match SAM and the SBIR Company Registry exactly. [source](https://seedfund.nsf.gov/solicitation-eligibility/)
- [ ] Review and submit. [source](https://seedfund.nsf.gov/how-to-submit/research/)
- [ ] Give the PI the Authorized Organizational Representative (AOR) role — NSF recommends this for the PI, and only PIs with AOR privileges can submit. [source](https://seedfund.nsf.gov/how-to-submit/research/)
- [ ] Allow up to 48 hours for registration to complete. [source](https://seedfund.nsf.gov/apply/full-proposal/)
- [ ] Confirm who is allowed to register the organization in Research.gov before relying on it — one summary suggests only the SAM Point of Contact can; this was not independently verified (see Open items). [source](https://resources.research.gov/common/attachment/Desktop/Single_ID_Help.pdf)

## Step 4: SBIR Company Registry (before full proposal)

Can be started early; all SBIR/STTR applicants must register here in addition to SAM.
[source](https://www.sbir.gov/faq/company-registry)

- [ ] Register the company in the SBIR Company Registry, in addition to SAM. [source](https://www.sbir.gov/faq/company-registry)
- [ ] Keep company details identical to SAM and Research.gov. [source](https://seedfund.nsf.gov/solicitation-eligibility/)
- [ ] Recommended order across all three systems: SAM.gov, then Research.gov, then SBIR Company Registry. [source](https://seedfund.nsf.gov/how-to-submit/required-registrations/)
- [ ] Record the Business Concern Control ID (SBC ID) issued by the registry — it is required in the Research.gov application. Entry point: `https://app.www.sbir.gov/company-registration/overview`. [source](https://seedfund.nsf.gov/apply/full-proposal/)
- [ ] To download proof of registration: log in > Dashboard > My Document Box > "Download SBC Registration". [source](https://www.sbir.gov/faq/company-registry)

## Open items (Jordan)

- **Which company/entity is the SBIR applicant?** Undecided — nothing above can start until a
  real company exists. [source](PRD.md) (§9)
- **Who is the PI?** Undecided — must satisfy the 51%-employment and effort rules above once
  named. [source](PRD.md) (§9)
- **SBIR Company Registry turnaround** is not published anywhere found during this research pass.
  Treat as unknown until confirmed.
- **SBIR Company Registry form steps** are unverified — a search summary listed Certification
  Tool, UEI/Email Check, SBC Information, Points of Contact, then Registration Complete, but the
  live page only returned its title. Confirm the live form before relying on this order.
  [source](https://www.sbir.gov/faq/company-registry)
- **Who can register the organization in Research.gov** is unverified — a search summary of
  NSF's July 2026 account guide suggests only the SAM Point of Contact can; the source PDF
  returned a 403 during this research pass. Confirm first.
  [source](https://resources.research.gov/common/attachment/Desktop/Single_ID_Help.pdf)
- **Other upcoming pitch-process changes:** NSF mentioned a mid-December 2026 webinar on
  changes; its contents were not found. Recheck the critical-information page before pitching.
  [source](https://seedfund.nsf.gov/critical-information/)
