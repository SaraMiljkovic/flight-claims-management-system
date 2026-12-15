# Specification Review — P1

## Flight Claims Management System

**Source:** `6_flight_claims_requirements.pdf`. The original review used Version 1.3. The NFR check uses Version 1.5, Section 8.\
**Reference:** Assignment README.pdf, "Getting Started"  
**Scope:** Release 1 (R1)  
**Status:** Ready for Final Team Approval (PR #4)

---

## 1. Planning Information

**Question:** Is sufficient information provided to create the project plan?

### Confirmed

- Target R1 duration: 8 weeks (40 working days).
- Project sponsor: Customer Service Director.
- Product Owner: Senior claims reviewer.
- Reference development team: Project Manager and developers A–D.
- R1 scope: 18 `Must` functional requirements and R1 non-functional requirements (`NFR-06`–`NFR-16`, `NFR-18`).
- Final delivery includes verification of `NFR-01`–`NFR-05` and system-wide correlation IDs and metrics (`NFR-17`).

**Finding:** The specification provides the main planning constraints.

**Decision:** Use the reference five-person project team at 100% availability with zero overlapping task assignments.

## 2. Consistency Between Sections

**Question:** Are requirements, scope, business rules and backlog consistent?

### Confirmed

- The specification defines R1, R2 and R3.
- R1 contains the mandatory claim-processing functionality.
- FR-24 and BR-06 both require independent second approval above EUR 400.
- FR-17 and FR-28 belong to R2.
- FR-50 belongs to R3.
- Section 8 separates R1 verification (`NFR-06`–`NFR-16`, `NFR-18`) from final delivery verification (`NFR-01`–`NFR-05`, `NFR-17`).

**Decision:** Use `6_flight_claims_requirements.pdf` (Version 1.3) as the official baseline without modification.

## 3. Must Requirement Coverage

**Question:** Does every Must requirement have a planned implementation task or user story?

### Confirmed

The specification defines 18 `Must` functional requirements:

- Access: FR-01 to FR-04.
- Submission: FR-10 to FR-13.
- Processing: FR-20 to FR-24.
- Notifications: FR-31 to FR-33.
- History: FR-60 and FR-61.

All 18 `Must` FRs (including FR-60/FR-61 audit history, automatic lifecycle transitions, and payment recording) are mapped to WBS leaf tasks in `wbs.md` and verified in `requirements-coverage.md`.

## 4. Missing or Implicit Work

**Question:** Does the plan need to include work that is not represented by an individual FR?

The following activities are explicitly included in the WBS and Gantt schedule:

| Activity | Supporting Source | WBS Task(s) |
|----------|-------------------|-------------|
| Staff training | Specification Section 3, NFR-11 | `6.2.2` |
| Production deployment | Specification Section 3 | `3.2.2`, `6.1.1`, `6.1.2` |
| Periodic automatic claim transitions | Specification Section 5.2 | `4.8.1`, `4.8.2` |
| Email retry mechanism | FR-33, NFR-06 | `4.5.3` |
| Audit/history implementation | FR-60, FR-61, NFR-10 | `4.7.1`–`4.7.3` |
| Security and authorization verification | NFR-07 to NFR-10 | `5.1.1`, `5.2.1` |
| Documentation and delivery | Assignment README | `6.1.1`, `6.2.1`, `6.2.3` |

**Finding:** All implicit operational, security, and lifecycle activities are accounted for in the WBS and schedule.

## 5. Cross-Reference Verification

**Question:** Do referenced sections, requirements and business rules exist?

### Confirmed

- FR-02 refers to the role-permissions matrix in Section 2.
- FR-13 refers to the appeal process in Section 5.2.
- FR-24 refers to BR-06.
- FR-33 refers to NFR-06.
- FR-22 refers to the claim lifecycle in Section 5.
- FR-60 and FR-61 define claim-history requirements.
- Section 8 defines R1 vs. final delivery NFR verification gates.

**Finding:** All cross-references across Sections 2–10 have been verified and are consistent.

## 6. Units and Boundary Conditions

**Question:** Are time limits, amounts and boundary values clearly defined?

### Confirmed

| Constraint | Specified Value |
|------------|-----------------|
| R1 duration | 40 weekdays from `2026-12-09` through `2027-02-02` inclusive. M4 is a zero-duration acceptance milestone on `2027-02-03`. |
| Calendar | Planning assumption: Monday–Friday are working days, with no public holiday exceptions. |
| Four-eyes threshold | Approval amount > EUR 400 |
| Direct approval | Amount <= EUR 400 |
| Standard approval ceiling | EUR 600 |
| Baggage approval ceiling | EUR 1,500 |
| Appeal window | 30 calendar days |
| Appeal limit | Once per claim |
| Automatic transition job | At least once per hour |
| Email retry window | Up to 24 hours |
| PNR length | 6 characters |
| Staff usability target | ≤ 2 errors/hour after 2 hours of training (`NFR-11`) |
| Passenger submission flow | ≤ 3 steps (`NFR-12`) |
| Browser and viewport support | Latest two versions each of Chrome, Firefox, Edge and Safari, with viewport widths ≥ 360px (`NFR-14`) |
| Automated test coverage | ≥ 80% of new code (`NFR-15`) |

**Finding:** All R1 thresholds, units, validation rules, and security constraints are explicitly defined and reflected in WBS tasks `4.1.1`–`4.8.2` and verification tasks `5.1.1`–`5.2.3`.

### Final delivery criteria

Section 8 of Version 1.5 assigns these checks to final system delivery, after R1.

| ID | Acceptance criterion | Verification |
|----|----------------------|--------------|
| NFR-01 | With 300 concurrent users, 95% of API requests complete in < 300 ms. | Load test |
| NFR-02 | The claims list loads in < 2 seconds for queues of up to 2,000 claims. | Load test |
| NFR-03 | Support 60,000 new claims per year and retain five years of history while continuing to meet NFR-01. | Test with synthetic data |
| NFR-04 | Monthly availability is ≥ 99.5%, measured around the clock for the passenger portal and during business hours for staff. | Availability monitoring |
| NFR-05 | Deploy new releases without interrupting service (zero downtime). | Deployment pipeline test |
| NFR-17 | Across the system, log every HTTP request with a correlation ID and expose metrics for latency, error rate and queue size. | Review monitoring data |

---

## 7. Findings and Decisions Register

| ID | Observation | Classification | Status / Action |
|----|-------------|----------------|-----------------|
| REV-01 | Official specification baseline confirmed as `6_flight_claims_requirements.pdf` (Version 1.3) | Version verification | Original review completed against Version 1.3. Section 8 checked against Version 1.5. |
| REV-02 | Complete WBS and verification coverage established for all 18 Must FRs and R1 NFRs (`NFR-06`–`NFR-16`, `NFR-18`) | Planning task | Completed — Matrices recorded in `README.md`, `wbs.md`, and `requirements-coverage.md` |
| REV-03 | FR-60/FR-61 coverage verified against backlog and WBS (`4.7.1`–`4.7.3`) | Traceability review | Completed |
| REV-04 | BR-06 requires two different approvers above EUR 400 | Critical design constraint | Dedicated PERT tasks (`4.4.1`–`4.4.4`) and risk entry (`R-01`) |
| REV-05 | Automatic hourly jobs and EU deployment included in planning (`4.8.1`–`4.8.2`, `3.2.2`, `6.1.1`–`6.1.2`) | WBS completeness | Completed |

## 8. Specification Modification Decision

**Proposed Decision:** **Do not modify** the official requirements specification (`6_flight_claims_requirements.pdf`, Version 1.3). All R1 functional requirements, business rules, thresholds, and non-functional requirements are clear and consistent.

**Review Status:** Submitted in PR #4 for final peer review and merge approval.

## 9. Planning Readiness Summary

All P1 planning deliverables are prepared and synchronized for final PR #4 review:
1. Official specification Version 1.3 verified and confirmed.
2. Six-point review completed with the recommendation not to modify the specification.
3. Three-level WBS finalized in `wbs.md` (52 leaf tasks, single resource ownership).
4. All 18 Must FRs and R1 NFRs (`NFR-06`–`NFR-16`, `NFR-18`) mapped to WBS and verification tasks (`NFR-01`–`NFR-05` and `NFR-17` scoped to final delivery).
5. Durations, PERT estimates, dependencies, milestones (`M1`–`M4`), critical path, and baseline (`R1 Baseline`) modeled in `flight-claims-r1.gan` and `flight-claims-r1-gantt.pdf` (`2026-12-09` to `2027-02-02`, with `M4` on `2027-02-03` and zero resource overlaps).