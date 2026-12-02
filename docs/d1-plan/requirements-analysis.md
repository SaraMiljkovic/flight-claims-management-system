 4.1.1, 4.1.5 |
# Requirements Analysis — R1
 4.1.2 |
## Flight Claims Management System
 4.1.3, 4.6.1 |
**Course:** Design and Development of Information Systems  
**University:** University of West Attica  
**Source:** 6_flight_claims_requirements.pdf  
**Scope:** Release 1 (R1 — MVP)  
**Status:** Initial requirements review; WBS mapping recorded
 4.1.4, 4.1.5 |
---
 4.2.1, 4.2.4 |
## 1. Purpose
 4.2.2 |
This document organizes the mandatory functional requirements of the Flight Claims Management System for Release 1 (R1).
 4.2.3 |
It supports:
- Requirements traceability.
- Work Breakdown Structure (WBS) preparation.
- Mapping functional requirements to user stories.
- Identification of business rules and dependencies.
- Verification that all Must requirements are covered.
 4.2.4, 4.2.5 |
The requirements are taken from Section 4 of the official specification.
 4.3.1, 4.3.5 |
R1 includes all Must functional requirements and the non-functional requirements applicable to R1, as defined in Sections 3 and 8.
 4.3.2 |
## 2. Requirements Classification
 4.3.3, 4.3.5, 4.6.1–4.6.3 |
Requirements are prioritized using the MoSCoW method:
 4.3.4, 4.3.5 |
| Priority | Meaning | Planned Release |
|----------|---------|-----------------|
| Must (M) | Mandatory functionality | R1 |
| Should (S) | Important functionality | R2 |
| Could (C) | Optional functionality | R3 |
 4.4.1–4.4.4 |
This document focuses on the 18 Must functional requirements of R1.
 4.5.1 |
## 3. Mandatory Functional Requirements
 4.5.2 |
### 3.1 Access and User Accounts
 4.5.3 |
| ID | Requirement Description | Related Rules | User Story | WBS Task |
|----|-------------------------|---------------|------------|----------|
| FR-01 | Users authenticate using email and password. | NFR-07 | Story 11 | 4.1.1, 4.1.5 |
| FR-02 | The system enforces role-based access control for all six user roles. | FR-03, NFR-09 | Story 10 | 4.1.2 |
| FR-03 | Passengers access only their own claims. Finance accesses only permitted approved or paid claims, without attachments or messages. IBAN is visible only to Finance and the claim's passenger. | NFR-09 | Stories 2, 14 | 4.1.3, 4.6.1 |
| FR-04 | Administrators manage staff accounts, roles and teams. Each team must retain at least two active senior reviewers. Passengers register themselves. | BR-06 | Story 10 | 4.1.4, 4.1.5 |
 4.7.1, 4.7.2 |
### 3.2 Claim Submission and Passenger Portal
 4.7.2, 4.7.3 |
| ID | Requirement Description | Related Rules | User Story | WBS Task |
|----|-------------------------|---------------|------------|----------|
| FR-10 | Passengers submit claims containing PNR, flight number, flight date, claim type, description, beneficiary name and IBAN. | FR-03, NFR-09 | Story 1 | 4.2.1, 4.2.4 |
| FR-11 | Each claim receives a unique, human-readable reference number and submission timestamp. | BG-1 | Story 1 | 4.2.2 |
| FR-12 | New claims are automatically routed to the team responsible for their claim type. | BR-04, BR-05 | Story 1 | 4.2.3 |
| FR-13 | Passengers view their claims, current status, latest update and approved amount. Rejected claims may be appealed once within 30 calendar days, with mandatory justification. | BR-01, BR-02, Section 5.2 | Stories 2, 13 | 4.2.4, 4.2.5 |

### 3.3 Claim Processing and Approval

| ID | Requirement Description | Related Rules | User Story | WBS Task |
|----|-------------------------|---------------|------------|----------|
| FR-20 | Handlers view their team's claim queue. In R1, claims are ordered by claim type priority and then submission time. | Section 4.3 | Story 3 | 4.3.1, 4.3.5 |
| FR-21 | A handler takes ownership of an unassigned claim from their own team's queue. | BR-03, BR-04 | Story 3 | 4.3.2 |
| FR-22 | The assigned handler processes claims through permitted state transitions, requests information, approves valid amounts or rejects with justification. Finance records payments for approved claims. | BR-01, BR-02, Section 5.2 | Stories 9, 14 | 4.3.3, 4.3.5, 4.6.1–4.6.3 |
| FR-23 | Passengers and authorized team staff exchange messages within a claim. | FR-03, FR-31, FR-32 | Story 9 | 4.3.4, 4.3.5 |
| FR-24 | Approval amounts above EUR 400 require a proposal followed by confirmation from a different senior reviewer in the same team. The senior can also return the proposal with a comment. | BR-06 | Story 12 | 4.4.1–4.4.4 |

### 3.4 Email Notifications

| ID | Requirement Description | Related Rules | User Story | WBS Task |
|----|-------------------------|---------------|------------|----------|
| FR-31 | Passengers receive email notifications for claim submission, status changes and staff messages. | IF-01 | Story 4 | 4.5.1 |
| FR-32 | Staff receive email notifications for assignments, passenger replies, second approvals, appeals and approval proposal outcomes. | BR-06, IF-01 | Stories 3, 12, 13 | 4.5.2 |
| FR-33 | Email delivery failures do not block user actions. Failed notifications are retried later. | NFR-06 | Story 4 | 4.5.3 |

### 3.5 Claim History and Audit

| ID | Requirement Description | Related Rules | User Story | WBS Task |
|----|-------------------------|---------------|------------|----------|
| FR-60 | The system records changes to claim status, assignment, type and amount, approval proposals and decisions, and IBAN changes without recording IBAN values. | NFR-09 | Story 14 (partial) | 4.7.1, 4.7.2 |
| FR-61 | Authorized staff can view the immutable claim history according to their permissions. | FR-02, Section 2 | Story 14 (partial) | 4.7.2, 4.7.3 |

**Total mandatory functional requirements: 18**

## 4. Critical Business Rules

### BR-01 — Claim Closure

A claim may become Closed only from Approved, after payment registration, or from Rejected.

### BR-02 — Closed Claim Immutability

A Closed claim cannot be modified.

### BR-03 — Single Claim Owner

A claim in In Review, Awaiting Information or Pending Approval must have exactly one assigned owner.

### BR-04 — Team Assignment Restrictions

Handlers may take claims only from their own team's queue.

### BR-05 — Claim Type Changes

Changes to a claim's type are subject to authorization and team-routing restrictions.

In R1, an In Review claim can change only to another claim type handled by the same team.

### BR-06 — Four-Eyes Approval

Claims with approval amounts above EUR 400 require two different users:

1. The assigned claim owner proposes approval.
2. A senior reviewer of the same team confirms or returns the proposal.
3. The reviewer must not be the user who proposed the approval.

If the proposal is returned, a comment is mandatory.

This is the principal high-risk requirement of R1 and requires dedicated planning, estimation and architectural documentation.

## 5. Claim Lifecycle

The system defines seven claim states:

| State | Description |
|-------|-------------|
| SUBMITTED | Claim submitted and not yet assigned |
| IN_REVIEW | Claim assigned and under evaluation |
| AWAITING_INFO | Waiting for additional passenger information |
| PENDING_APPROVAL | Approval proposal above EUR 400 awaiting second review |
| APPROVED | Claim approved and awaiting payment |
| REJECTED | Claim rejected with justification |
| CLOSED | Final state; no further modifications permitted |

All state transitions must follow Section 5.2 of the specification.

Automatic transitions and the permitted appeal process must also be included in R1 planning.

## 6. R1 Non-Functional Requirements

According to Section 8, the following requirements must be verified at R1 delivery:

- NFR-06: Reliable email delivery and retry.
- NFR-07: HTTPS and secure password storage.
- NFR-08: Protection against high-severity OWASP Top 10 vulnerabilities.
- NFR-09: Authorization and data isolation.
- NFR-10: GDPR compliance and EU data residency.
- NFR-11: Staff usability.
- NFR-12: Claim submission within three steps.
- NFR-13: WCAG 2.1 AA accessibility.
- NFR-14: Browser and mobile-screen compatibility.
- NFR-15: Automated test coverage of at least 80%.
- NFR-16: Containerized local execution.
- NFR-18: Automated CI pipeline.

NFR-01 to NFR-05 and NFR-17 are verified at final system delivery.

These requirements describe the planned real system. Their implementation is not required as part of the coursework's design deliverables.

## 7. Requirements Traceability

The table below maps each mandatory requirement to the corresponding WBS task IDs in `wbs.md` and the initial user-story references.

| Requirement | WBS Task | User Story | Coverage |
|-------------|----------|------------|----------|
| FR-01 | 4.1.1, 4.1.5 | 11 | Mapped |
| FR-02 | 4.1.2 | 10 | Mapped |
| FR-03 | 4.1.3, 4.6.1 | 2, 14 | Mapped |
| FR-04 | 4.1.4, 4.1.5 | 10 | Mapped |
| FR-10 | 4.2.1, 4.2.4 | 1 | Mapped |
| FR-11 | 4.2.2 | 1 | Mapped |
| FR-12 | 4.2.3 | 1 | Mapped |
| FR-13 | 4.2.4, 4.2.5 | 2, 13 | Mapped |
| FR-20 | 4.3.1, 4.3.5 | 3 | Mapped |
| FR-21 | 4.3.2 | 3 | Mapped |
| FR-22 | 4.3.3, 4.3.5, 4.6.1–4.6.3 | 9, 14 | Mapped |
| FR-23 | 4.3.4, 4.3.5 | 9 | Mapped |
| FR-24 | 4.4.1–4.4.4 | 12 | Mapped |
| FR-31 | 4.5.1 | 4 | Mapped |
| FR-32 | 4.5.2 | 3, 12, 13 | Mapped |
| FR-33 | 4.5.3 | 4 | Mapped |
| FR-60 | 4.7.1, 4.7.2 | 14 (partial) | Mapped |
| FR-61 | 4.7.2, 4.7.3 | 14 (partial) | Mapped |

## 8. Initial Review Notes

- The R1 scope contains 18 mandatory functional requirements.
- The BR-06 four-eyes approval rule requires special attention.
- The claim lifecycle includes seven states.
- R1 includes automatic closure and appeals.
- Deadline calculation and automatic escalation belong to R2, but BR-10 to BR-13 must appear in the BPMN deliverable P4.
- The current initial backlog should be reviewed for complete coverage of FR-60 and FR-61.
- All 18 Must requirements are mapped to WBS tasks in section 7 and `wbs.md`.
- The formal six-question specification consistency review is pending.

## 9. Next Steps

1. Review the specification using the six questions in the assignment README.
2. Confirm whether the specification will be modified.
3. Review the WBS hierarchy and leaf-task granularity with the team.
4. Confirm the requirements-to-WBS mappings in section 7 against the approved WBS.
5. Estimate durations, dependencies and resources.
6. Prepare PERT estimates for uncertain tasks, especially FR-24 / BR-06.
7. Review the requirements-to-WBS mapping with the team before finalizing P1.
