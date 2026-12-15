# Work Breakdown Structure (WBS)
## Flight Claims Management System — Release 1

**Deliverable:** P1 — Project Planning  
**Scope:** R1 (MVP)  
**Target duration:** 40 weekdays (8 weeks)\
**Status:** Finalized — aligned with `flight-claims-r1.gan` (`2026-12-09` to `2027-02-03`)

---

## 1. Purpose

This WBS defines the work required for the hypothetical development team to deliver R1 of the Flight Claims Management System.

It is based on:
- Section 3: R1 Scope
- Section 4: Functional Requirements
- Section 5: Claim Lifecycle and Business Rules
- Section 7: Data and Interfaces
- Section 8: Non-Functional Requirements
- Assignment README: P1 Acceptance Criteria

Each leaf task has one accountable resource and a specific deliverable.

Durations, dependencies, milestones, critical path and baseline (`R1 Baseline`) are defined and maintained in `flight-claims-r1.gan` and exported to `flight-claims-r1-gantt.pdf`.

## 2. Project Resources

| ID | Role | Availability |
|---|---|---|
| PM | Project Manager / Analyst | 100% |
| A | Senior Backend Developer | 100% |
| B | Backend Developer | 100% |
| C | Frontend Developer | 100% |
| D | DevOps / Testing Engineer | 100% |

These are hypothetical project resources, not the student team members.

---

# 3. WBS Task Breakdown

## 1. Project Management

### 1.1 Planning and Coordination

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 1.1.1 | Review R1 requirements and scope | PM | Validated scope |
| 1.1.2 | Prepare WBS and resource allocation | PM | WBS and resource plan |
| 1.1.3 | Estimate tasks and establish schedule | PM | Approved project schedule |

### 1.2 Monitoring and Risk Management

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 1.2.1 | Identify and assess project risks | PM | Risk register |
| 1.2.2 | Monitor project progress and dependencies | PM | Progress records |
| 1.2.3 | Coordinate R1 acceptance and scope decisions | PM | Decision and acceptance records |

## 2. System Design

### 2.1 Architecture Design

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 2.1.1 | Define system architecture | A | Architecture design |
| 2.1.2 | Design the relational database | A | Database schema |
| 2.1.3 | Define authorization and IBAN protection design | A | Security design |

### 2.2 Functional and Interface Design

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 2.2.1 | Design claim lifecycle and transitions | A | State transition design |
| 2.2.2 | Design the four-eyes approval workflow | A | Approval workflow design |
| 2.2.3 | Design passenger and staff interfaces | C | UI design specifications |
| 2.2.4 | Define internal API and email integration contracts | B | Interface specifications |

## 3. Infrastructure Setup

### 3.1 Development Environment

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 3.1.1 | Configure development environments | D | Development environment |
| 3.1.2 | Configure the relational database | D | Database environment |
| 3.1.3 | Prepare container configuration | D | Container configuration |

### 3.2 Delivery Infrastructure

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 3.2.1 | Configure CI pipeline | D | CI pipeline |
| 3.2.2 | Prepare EU-hosted deployment environment | D | Deployment environment |
| 3.2.3 | Configure HTTPS and application secrets | D | Security configuration |

## 4. R1 Implementation

### 4.1 Authentication and Access Control

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.1.1 | Implement email/password authentication | B | Authentication service | FR-01 |
| 4.1.2 | Implement role-based authorization | A | Authorization rules | FR-02 |
| 4.1.3 | Enforce claim visibility and IBAN access restrictions | A | Data access controls | FR-03 |
| 4.1.4 | Implement staff, role and team administration, including the minimum senior constraint | B | Administration functions | FR-04 |
| 4.1.5 | Implement passenger self-registration and account interfaces | C | Account screens | FR-01, FR-04 |

### 4.2 Claim Submission and Passenger Portal

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.2.1 | Implement claim submission and field validation | B | Claim submission service | FR-10 |
| 4.2.2 | Implement unique claim numbering and timestamps | B | Claim identification logic | FR-11 |
| 4.2.3 | Implement automatic claim routing by type | B | Team routing logic | FR-12 |
| 4.2.4 | Build submission and passenger claim-list screens | C | Passenger portal | FR-10, FR-13 |
| 4.2.5 | Implement appeal eligibility, justification and automatic senior assignment | A | Appeal processing logic | FR-13 |

### 4.3 Claim Assignment and Processing

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.3.1 | Implement R1 claim queue ordering | B | Team queue service | FR-20 |
| 4.3.2 | Implement claim ownership and single-owner constraints | A | Claim assignment logic | FR-21 |
| 4.3.3 | Implement state transitions, approval limits and rejection validation | A | Claim workflow logic | FR-22 |
| 4.3.4 | Implement passenger/staff messaging | B | Messaging service | FR-23 |
| 4.3.5 | Build staff queue, claim details and decision interfaces | C | Staff processing screens | FR-20–FR-23 |

### 4.4 Four-Eyes Approval Workflow

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.4.1 | Implement approval proposal creation for amounts above EUR 400 | A | Approval proposal logic | FR-24 |
| 4.4.2 | Enforce a different senior reviewer from the same team | A | Independent approval guard | FR-24 |
| 4.4.3 | Implement proposal confirmation and return with mandatory comment | B | Approval decision handlers | FR-24 |
| 4.4.4 | Build senior approval review interface | C | Senior approval screen | FR-24 |

### 4.5 Email Notifications

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.5.1 | Implement passenger email notifications | B | Passenger notification service | FR-31 |
| 4.5.2 | Implement staff and senior email notifications | B | Staff notification service | FR-32 |
| 4.5.3 | Implement non-blocking email delivery and retry handling | B | Reliable email delivery mechanism | FR-33 |

### 4.6 Payment Registration

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.6.1 | Implement authorized access to approved payment records | A | Finance access logic | FR-03, FR-22 |
| 4.6.2 | Implement payment registration and duplicate-payment prevention | B | Payment registration service | FR-22 |
| 4.6.3 | Build Finance payment registration interface | C | Finance screen | FR-22 |

### 4.7 Claim History and Audit

| ID | Leaf Task | Owner | Deliverable | FR |
|---|---|---|---|---|
| 4.7.1 | Implement audit events for claim changes and approvals | B | Audit event recording | FR-60 |
| 4.7.2 | Protect history against modification and sensitive-value exposure | A | Immutable history rules | FR-60, FR-61 |
| 4.7.3 | Implement authorized history viewing | C | History interface | FR-61 |

### 4.8 Automatic Claim Processing

| ID | Leaf Task | Owner | Deliverable | Reference |
|---|---|---|---|---|
| 4.8.1 | Implement automatic return from Awaiting Information after 30 calendar days | B | Information timeout job | Section 5.2 |
| 4.8.2 | Implement automatic rejection closure and appeal-related closure rules | B | Closure scheduling logic | Section 5.2 |

## 5. Testing and Quality Assurance

### 5.1 Functional and Integration Testing

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 5.1.1 | Test authentication, roles and claim isolation | D | Authorization test results |
| 5.1.2 | Test submission, assignment and claim lifecycle | D | Workflow test results |
| 5.1.3 | Test four-eyes approval and prohibited transitions | D | Approval test results |
| 5.1.4 | Test email failure/retry, payment registration and automatic transitions | D | Integration test results |

### 5.2 Non-Functional Verification

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 5.2.1 | Verify security, privacy and audit controls | D | Security verification report |
| 5.2.2 | Verify accessibility, usability and browser compatibility | D | Usability and compatibility report |
| 5.2.3 | Verify automated test coverage and container startup | D | Coverage and environment report |

## 6. Deployment and Delivery

### 6.1 Production Preparation

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 6.1.1 | Prepare release configuration and deployment documentation | D | Release package |
| 6.1.2 | Perform R1 deployment and smoke verification | D | Verified deployment |

### 6.2 Acceptance and Handover

| ID | Leaf Task | Owner | Deliverable |
|---|---|---|---|
| 6.2.1 | Prepare operational and user documentation | PM | User and operational guides |
| 6.2.2 | Organize staff training and handover | PM | Training and handover record |
| 6.2.3 | Coordinate final acceptance with Product Owner | PM | R1 acceptance record |

---

## 4. Mandatory Requirements Coverage

### 4.1 Functional Requirements Mapping (Must FRs)

| Requirement | WBS Tasks |
|---|---|
| FR-01 | 4.1.1, 4.1.5 |
| FR-02 | 4.1.2 |
| FR-03 | 4.1.3, 4.6.1 |
| FR-04 | 4.1.4, 4.1.5 |
| FR-10 | 4.2.1, 4.2.4 |
| FR-11 | 4.2.2 |
| FR-12 | 4.2.3 |
| FR-13 | 4.2.4, 4.2.5 |
| FR-20 | 4.3.1, 4.3.5 |
| FR-21 | 4.3.2 |
| FR-22 | 4.3.3, 4.3.5, 4.6.1–4.6.3 |
| FR-23 | 4.3.4, 4.3.5 |
| FR-24 | 4.4.1–4.4.4 |
| FR-31 | 4.5.1 |
| FR-32 | 4.5.2 |
| FR-33 | 4.5.3 |
| FR-60 | 4.7.1, 4.7.2 |
| FR-61 | 4.7.2, 4.7.3 |

**Functional Coverage:** 18/18 Must FRs mapped to planned tasks.

### 4.2 Non-Functional Requirements Mapping (R1 Verification Scope)

Per Section 8 of the official specification, R1 verifies `NFR-06`–`NFR-16` and `NFR-18`, while `NFR-01`–`NFR-05` and `NFR-17` apply to final delivery:

| Requirement | Description (Specification §8) | Implementation / Setup Tasks | Verification Tasks |
|---|---|---|---|
| NFR-06 | Non-blocking email delivery & retry handling up to 24h | 2.2.4, 4.5.3 | 5.1.4 |
| NFR-07 | HTTPS transport (`TLS 1.2+`) & secure password hashing (`bcrypt`/`argon2`) | 2.1.3, 3.2.3, 4.1.1 | 5.1.1, 5.2.1 |
| NFR-08 | No high-severity OWASP Top 10 vulnerabilities | 2.1.3, 3.2.3, 4.1.1–4.1.3, 4.2.1 | 5.2.1 |
| NFR-09 | Access isolation & protection of passenger requests and IBAN data | 2.1.3, 4.1.3, 4.6.1, 4.7.2 | 5.1.1, 5.2.1 |
| NFR-10 | GDPR compliance, EU data storage & access audit logs | 3.2.2, 4.7.1, 4.7.2 | 5.1.1, 5.2.1 |
| NFR-11 | Staff usability after 2 hours of training (≤ 2 errors/hour) | 2.2.3, 4.3.5, 4.4.4, 4.6.3, 6.2.1, 6.2.2 | 5.2.2 |
| NFR-12 | Passenger claim submission in no more than 3 steps | 2.2.3, 4.2.4 | 5.2.2 |
| NFR-13 | WCAG 2.1 Level AA accessibility compliance | 2.2.3, 4.1.5, 4.2.4, 4.3.5 | 5.2.2 |
| NFR-14 | Support the latest two versions of each browser (Chrome, Firefox, Edge and Safari) and viewport widths ≥ 360px | 2.2.3, 4.2.4, 4.3.5 | 5.2.2 |
| NFR-15 | Automated test coverage of ≥ 80% of new code | 3.2.1, 5.1.1–5.1.4 | 5.2.3 |
| NFR-16 | Containerization & one-command local startup | 3.1.3, 6.1.1 | 5.2.3, 6.1.2 |
| NFR-18 | Automated CI pipeline (build, tests & security checks) | 3.2.1 | 5.2.3, 6.1.2 |

See the [final delivery criteria](specification-review.md#final-delivery-criteria) for `NFR-01`–`NFR-05` and system-wide correlation IDs and metrics (`NFR-17`).

This confirms mapping coverage across all R1 functional and non-functional requirements, not completed implementation or testing.

## 5. R1 Scope Boundaries

The following are outside R1 implementation:

- Attachment upload (FR-14).
- Advanced claim search (FR-15).
- External REST submission API (FR-16).
- Flight data integration (FR-17).
- Internal notes and senior reassignment (FR-25/26).
- Duplicate-claim detection (FR-27).
- Automatic compensation calculation (FR-28).
- Deadline calculation and escalation (FR-40–FR-43).
- Dashboard and reports (FR-50–FR-52).

These belong to later releases.

The mandatory BPMN coursework deliverable P4 must nevertheless model the BR-10–BR-13 escalation rules.

## 6. Planning Assumptions

- The reference team contains PM and developers A–D.
- Initial resource availability is 100%.
- R1 execution spans 40 weekdays from `2026-12-09` through `2027-02-02` inclusive. M4 is a zero-duration acceptance milestone on `2027-02-03`.
- Planning assumption: Monday–Friday are working days, with no public holiday exceptions.
- The existing corporate SMTP service is used.
- Production data is hosted within the EU.
- A relational open-source database is used.
- The UI supports Greek and English.
- The planned development tasks represent hypothetical work, not code required from the student team.

## 7. Tasks Requiring Special Estimation

The following tasks are candidates for PERT analysis:

- 4.3.2 — Concurrent claim ownership.
- 4.4.2 — Independent senior approval enforcement.
- 4.4.3 — Approval confirmation and return.
- 4.5.3 — Reliable email delivery and retries.
- 4.8.2 — Automatic closure rules.

At least the four-eyes approval work must receive dedicated PERT estimation, as required by the specification.

## 8. Planning Completion Summary

All P1 planning activities for Release 1 have been finalized and synchronized across deliverables:

- **Task Granularity & Ownership:** All 52 WBS leaf tasks are defined with single accountable resources (`PM`, `A`, `B`, `C`, `D`) and concrete deliverables.
- **Duration & PERT Estimation:** Leaf-task durations are estimated and documented in `README.md`, including three-point PERT estimation for high-uncertainty tasks (`4.3.2`, `4.4.2`, `4.4.3`, `4.5.3`, `4.8.2`).
- **Schedule, Dependencies & Critical Path:** All tasks, predecessors, milestones (`M1`–`M4`), and the critical path are modeled in `flight-claims-r1.gan` and exported to `flight-claims-r1-gantt.pdf` (`2026-12-09` to `2027-02-03`), with zero resource overlaps.
- **Baseline & Risk Management:** The approved schedule is saved as `R1 Baseline` in GanttProject, and the R1 risk register and specification modification decisions are finalized in `README.md` and `specification-review.md`.