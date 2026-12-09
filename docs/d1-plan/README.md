# P1 — Release 1 (R1) Project Plan
## Flight Claims Management System

**Course:** Design and Development of Information Systems (UNIWA)  
**Deliverable:** P1 — Project Planning (`git tag d1`)  
**Baseline Specification:** `6_flight_claims_requirements.pdf` (Version 1.5)  
**Target R1 Duration:** 8 weeks (40 working days)

---

## 1. Specification Review & Modification Decision

* **Decision:** **Do not modify** the official requirements specification (`6_flight_claims_requirements.pdf`, Version 1.5).
* **Rationale:** A systematic six-point review (`specification-review.md`) confirmed that v1.5 resolves all earlier specification ambiguities and provides a complete, consistent baseline for Release 1 (R1). All 18 mandatory (`Must`) functional requirements, lifecycle transitions (§5), and R1 non-functional requirements (§8) are clearly defined with unambiguous units and thresholds.

---

## 2. Project Team & Resource Allocation

In accordance with §1.5 of the specification and the assignment guidelines, R1 is planned for a hypothetical five-person software delivery team at **100% availability** throughout the project, with zero overlapping task assignments per resource:

| Resource ID | Role | Primary Responsibilities in R1 | Availability |
|---|---|---|---|
| **PM** | Project Manager / Analyst | Scope validation, WBS, schedule tracking, risk management, user documentation, staff training, and PO coordination | 100% |
| **A** | Senior Backend Developer | System architecture, DB schema, security/IBAN isolation, state machine, four-eyes approval (`BR-06`), and immutable history | 100% |
| **B** | Backend Developer | Authentication, claim submission/routing, team queues, messaging, email notifications/retries, payment registration, and 30-day scheduled jobs | 100% |
| **C** | Frontend Developer | UI/UX wireframes, passenger portal ($\le 3$ steps, WCAG 2.1 AA, EL/EN), and internal staff/senior/finance/admin interfaces | 100% |
| **D** | DevOps & QA Engineer | Dev/DB/container setup, CI pipeline, EU deployment environment, functional/integration/security testing ($\ge 80\%$ coverage), and production rollout | 100% |

---

## 3. Planning Assumptions & Scope Boundaries

* **R1 Scope:** Covers all **18 `Must` functional requirements** (`FR-01`–`FR-04`, `FR-10`–`FR-13`, `FR-20`–`FR-24`, `FR-31`–`FR-33`, `FR-60`–`FR-61`), the 7-state claim lifecycle (§5.2) including hourly scheduled jobs for 30-calendar-day timeouts, and the **12 R1 non-functional requirements** (`NFR-06`–`NFR-16`, `NFR-18`).
* **Deferred to R2/R3:** Attachments (`FR-14`), advanced search (`FR-15`), external REST API (`FR-16`), flight data integration (`FR-17`), internal notes & senior reassignment (`FR-25`–`FR-26`), duplicate detection (`FR-27`), automatic compensation calculation (`FR-28`), deadline calculation/escalation (`FR-40`–`FR-43`), and dashboards/exports (`FR-50`–`FR-52`).
* **Operational Assumptions:** Existing corporate SMTP server (`C-02`), EU-hosted cloud infrastructure (`C-01`), open-source relational database (`C-03`), bilingual UI in Greek and English (`C-04`), weekly Product Owner availability (`A-02`), and no legacy spreadsheet data migration (`A-03`).

---

## 4. PERT Duration Estimation for Uncertain Tasks

For high-risk and uncertain tasks identified in `wbs.md` (§7), expected durations ($E$) are calculated using the three-point PERT formula $E = \frac{O + 4M + P}{6}$ and rounded to whole working days:

| WBS ID | Task Name | Optimistic ($O$) | Most Likely ($M$) | Pessimistic ($P$) | Expected ($E$) | Planned Duration |
|---|---|---:|---:|---:|---:|---:|
| **4.3.2** | Implement claim ownership and single-owner constraints | 1 | 2 | 3 | 2.00 | **2 days** |
| **4.4.2** | Enforce a different senior reviewer from the same team (`BR-06`) | 2 | 3 | 5 | 3.17 | **3 days** |
| **4.4.3** | Implement proposal confirmation and return with mandatory comment | 1 | 2 | 3 | 2.00 | **2 days** |
| **4.5.3** | Implement non-blocking email delivery and retry handling (`NFR-06`) | 1 | 2 | 4 | 2.17 | **2 days** |
| **4.8.2** | Implement automatic rejection closure and appeal closure rules | 1 | 2 | 3 | 2.00 | **2 days** |

---

## 5. Schedule Summary, Critical Path & Milestones

* **Total Planned Duration:** **38 working days** (within the 40-working-day / 8-week target, leaving a 2-day schedule buffer).
* **Critical Path:** `1.1.1` $\rightarrow$ `1.1.2` $\rightarrow$ `1.1.3` $\rightarrow$ `2.1.1` $\rightarrow$ `2.1.2` $\rightarrow$ `2.1.3` $\rightarrow$ `2.2.1` $\rightarrow$ `2.2.2` $\rightarrow$ `4.1.2` $\rightarrow$ `4.1.3` $\rightarrow$ `4.3.2` $\rightarrow$ `4.3.3` $\rightarrow$ `4.4.1` $\rightarrow$ `4.4.2` $\rightarrow$ `4.4.3` $\rightarrow$ `4.4.4` $\rightarrow$ `5.1.3` $\rightarrow$ `5.2.1` $\rightarrow$ `6.1.1` $\rightarrow$ `6.1.2` $\rightarrow$ `6.2.3`.
* **Key Milestones:**
  * **M1 (Day 4):** R1 Plan & WBS Approved (`1.1.3` complete)
  * **M2 (Day 13):** System & UI Design Complete (`2.2.2`, `2.2.3`, `2.2.4` complete)
  * **M3 (Day 30):** R1 Implementation Complete (`4.4.4`, `4.6.3`, `4.7.3`, `4.8.2` complete)
  * **M4 (Day 38):** R1 Production Rollout & PO Acceptance (`6.2.3` complete)

---

## 6. Mandatory Requirements Coverage Matrix (18/18 Must FRs)

| FR ID | Requirement Summary | WBS Leaf Tasks | User Story (P2) |
|---|---|---|---|
| **FR-01** | User authentication (email/password) & self-registration | `4.1.1`, `4.1.5` | Story 11 |
| **FR-02** | Role-based access control (6 roles) | `4.1.2` | Story 10 |
| **FR-03** | Claim visibility isolation & IBAN protection | `4.1.3`, `4.6.1` | Stories 2, 14 |
| **FR-04** | Staff/team management ($\ge 2$ active seniors per team) | `4.1.4`, `4.1.5` | Story 10 |
| **FR-10** | Claim submission & input validation | `4.2.1`, `4.2.4` | Story 1 |
| **FR-11** | Unique claim reference number & timestamp | `4.2.2` | Story 1 |
| **FR-12** | Automatic routing to team queue by claim type | `4.2.3` | Story 1 |
| **FR-13** | Passenger claim tracking & single appeal within 30 days | `4.2.4`, `4.2.5` | Stories 2, 13 |
| **FR-20** | Team claim queue ordering (type priority + timestamp) | `4.3.1`, `4.3.5` | Story 3 |
| **FR-21** | Handler claim acquisition & single-owner rule | `4.3.2` | Story 3 |
| **FR-22** | State transitions, amount limits, rejection & payment recording | `4.3.3`, `4.3.5`, `4.6.1`–`4.6.3` | Stories 9, 14 |
| **FR-23** | Passenger–staff messaging within claim | `4.3.4`, `4.3.5` | Story 9 |
| **FR-24** | Two-step four-eyes approval for amounts `> EUR 400` (`BR-06`) | `4.4.1`–`4.4.4` | Story 12 |
| **FR-31** | Passenger email notifications | `4.5.1` | Story 4 |
| **FR-32** | Staff and senior email notifications | `4.5.2` | Stories 3, 12, 13 |
| **FR-33** | Non-blocking email delivery and retries (`NFR-06`) | `4.5.3` | Story 4 |
| **FR-60** | Immutable audit log recording (excluding IBAN values) | `4.7.1`, `4.7.2` | Story 14 |
| **FR-61** | Authorized read-only history viewing | `4.7.2`, `4.7.3` | Story 14 |

---

## 7. Deliverables in `docs/d1-plan/`

* `README.md` — R1 planning summary, specification decision, PERT calculations, and coverage matrix.
* `requirements-analysis.md` — Detailed analysis of the 18 Must FRs, business rules, and R1 NFRs.
* `specification-review.md` — Six-point specification consistency review.
* `wbs.md` — Three-level Work Breakdown Structure.
* `requirements-coverage.md` — Verification of Must FR-to-WBS mapping.
* `risk-register.md` — R1 project risk register with measurable triggers.
* `flight-claims-r1.gan` — GanttProject source file with saved baseline.
* `flight-claims-r1-gantt.pdf` — Exported Gantt chart showing critical path, resources, and milestones.