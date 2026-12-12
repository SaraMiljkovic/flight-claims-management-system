
# Specification Review — P1

## Flight Claims Management System

**Source:** 6_flight_claims_requirements.pdf  
**Reference:** Assignment README.pdf, "Getting Started"  
**Scope:** Release 1 (R1)  
**Status:** Finalized

---

## 1. Planning Information

**Question:** Is sufficient information provided to create the project plan?

### Confirmed

- Target R1 duration: 8 weeks (40 working days).
- Project sponsor: Customer Service Director.
- Product Owner: Senior claims reviewer.
- Reference development team: Project Manager and developers A–D.
- R1 scope: Must requirements and applicable R1 NFRs.
- R2 and R3 require separate approval.

**Finding:** The specification provides the main planning constraints.

**Decision:** Use the reference five-person project team
at 100% availability unless the team documents a justified adjustment.

## 2. Consistency Between Sections

**Question:** Are requirements, scope, business rules and backlog consistent?

### Confirmed

- The specification defines R1, R2 and R3.
- R1 contains the mandatory claim-processing functionality.
- FR-24 and BR-06 both require independent second approval above EUR 400.
- FR-17 and FR-28 belong to R2.
- FR-50 belongs to R3.

### Points requiring verification

- The README refers to a newer specification baseline than the uploaded PDF.
- The initial backlog does not explicitly provide a dedicated story for every requirement, although several requirements may be covered by a shared story.

**Decision:** Use the supplied official specification as the working baseline until a newer version is confirmed.

## 3. Must Requirement Coverage

**Question:** Does every Must requirement have a planned implementation task or user story?

### Confirmed

The specification defines 18 Must functional requirements:

- Access: FR-01 to FR-04.
- Submission: FR-10 to FR-13.
- Processing: FR-20 to FR-24.
- Notifications: FR-31 to FR-33.
- History: FR-60 and FR-61.

Initial user-story mappings are recorded in
`requirements-analysis.md`.

### Pending

- Assign at least one WBS task to each Must requirement.
- Verify complete coverage of FR-60 and FR-61.
- Verify coverage of automatic transitions and payment recording.

**Decision:** Create a requirements-to-WBS coverage matrix before finalizing P1.

## 4. Missing or Implicit Work

**Question:** Does the plan need to include work that is not represented by an individual FR?

The following activities must be considered during WBS preparation:

| Activity | Supporting Source |
|----------|-------------------|
| Staff training | Specification Section 3 |
| Production deployment | Specification Section 3 |
| Periodic automatic claim transitions | Specification Section 5.2 |
| Email retry mechanism | FR-33, NFR-06 |
| Audit/history implementation | FR-60, FR-61 |
| Security and authorization verification | NFR-07 to NFR-10 |
| Documentation and delivery | Assignment README |

**Finding:** These activities are required or implied by the specification and must not be omitted from the plan.

**Decision:** Include them in the relevant WBS work packages.

## 5. Cross-Reference Verification

**Question:** Do referenced sections, requirements and business rules exist?

### References checked

- FR-02 refers to the role-permissions matrix in Section 2.
- FR-13 refers to the appeal process in Section 5.2.
- FR-24 refers to BR-06.
- FR-33 refers to NFR-06.
- FR-22 refers to the claim lifecycle in Section 5.
- FR-60 and FR-61 define claim-history requirements.

**Finding:** The references listed above have identifiable targets.

**Pending:** Complete cross-reference review of all requirements.

## 6. Units and Boundary Conditions

**Question:** Are time limits, amounts and boundary values clearly defined?

### Confirmed

| Constraint | Specified Value |
|------------|-----------------|
| R1 duration | 40 working days |
| Four-eyes threshold | Approval amount > EUR 400 |
| Direct approval | Amount <= EUR 400 |
| Standard approval ceiling | EUR 600 |
| Baggage approval ceiling | EUR 1,500 |
| Appeal window | 30 calendar days |
| Appeal limit | Once per claim |
| Automatic transition job | At least once per hour |
| Email retry window | Up to 24 hours |
| PNR length | 6 characters |

The specification distinguishes calendar days from working time in the relevant sections.

**Finding:** The principal R1 thresholds are explicitly defined.

**Pending:** Verify remaining limits, including input validation and security-related constraints.

---

## 7. Findings and Decisions Register

| ID | Observation | Classification | Action |
|----|-------------|----------------|--------|
| REV-01 | Official specification baseline confirmed as `6_flight_claims_requirements.pdf` (Version 1.3) | Version verification | Completed — Version 1.3 confirmed across all D1 documents |
| REV-02 | Complete WBS coverage established for all 18 Must FRs and R1 NFRs (`NFR-06`–`NFR-16`, `NFR-18`) | Planning task | Completed — Coverage matrices recorded in `README.md`, `wbs.md`, and `requirements-coverage.md` |
| REV-03 | FR-60/FR-61 coverage verified against backlog and WBS (`4.7.1`–`4.7.3`) | Traceability review | Completed |
| REV-04 | BR-06 requires two different approvers above EUR 400 | Critical design constraint | Dedicated PERT tasks (`4.4.1`–`4.4.4`) and risk entry (`R-01`) |
| REV-05 | Automatic hourly jobs and EU deployment included in planning (`4.8.1`–`4.8.2`, `3.2.2`, `6.1.1`–`6.1.2`) | WBS completeness | Completed |

## 8. Specification Modification Decision

**Status:** Approved by both team members.

**Final Decision:** **Do not modify** the official requirements specification (`6_flight_claims_requirements.pdf`, Version 1.3). All R1 functional requirements, business rules, thresholds, and non-functional requirements are clear and consistent.

## 9. Completion Status

All P1 planning steps have been completed:
1. Official specification Version 1.3 verified and confirmed.
2. Six-point review completed and recorded with final "do not modify" decision.
3. Three-level WBS finalized in `wbs.md`.
4. All 18 Must FRs and R1 NFRs (`NFR-06`–`NFR-16`, `NFR-18`) mapped to WBS and verification tasks.
5. Durations, PERT estimates, dependencies, milestones (`M1`–`M4`), critical path, and baseline (`R1 Baseline`) finalized in `flight-claims-r1.gan` and `flight-claims-r1-gantt.pdf` (40 working days, `2026-12-09` to `2027-02-02`).