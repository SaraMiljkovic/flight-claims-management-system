# P2 — Product Backlog & Sprint 1

**GitHub Project:** [Flight Claims Management System — Product Backlog & Sprint Planning](https://github.com/users/SaraMiljkovic/projects/4/views/1)  
**Repository:** [SaraMiljkovic/flight-claims-management-system](https://github.com/SaraMiljkovic/flight-claims-management-system)  
**Project status:** The board has been created and displays Title, Status, Release, Points and Sprint fields. Four two-week sprint iterations are present. The team has checked the workflow rules. Access checks are scheduled before submission.

## 1. Purpose and source baseline

This document records the Product Backlog for the Flight Claims Management System. It is based on Section 10 of the official requirements specification and the P2 acceptance criteria in the assignment README.

The official specification remains unchanged. Its 14 initial user stories, original indicative points and release assignments are retained as the baseline. Detailed acceptance criteria below clarify observable behavior using FR, BR and claim-lifecycle rules. Any refinement or proposed decomposition is explicitly identified.

The original 14 stories retain the indicative Story Points from Section 10 as the initial planning baseline. The US-07 dashboard epic is decomposed into five independently estimated child stories. The backlog order, sprint allocation and capacity assumptions were reviewed in [PR #25](https://github.com/SaraMiljkovic/flight-claims-management-system/pull/25#issuecomment-7651820547).

## 2. Team roles

| Member | Team role | Main responsibility |
|---|---|---|
| Sara Miljkovic | Product Owner (team) | Requirements, backlog refinement, priorities, acceptance criteria and acceptance of completed stories |
| Theofania | Scrum Master (team) | Coordination, GitHub Project and sprint organization, dependencies and progress tracking |

The assignment README distinguishes the team's Product Owner from the Product Owner of the hypothetical development project (the instructor). The team PO is responsible for closing issues only after acceptance.

## 3. Initial Product Backlog — all 14 specification stories

All 14 initial stories have been created as GitHub Issues. The issue descriptions contain the user story, FR/BR traceability, original indicative estimate, release and Given/When/Then acceptance criteria.

| ID | GitHub Issue | Summary | FR / BR | Initial points | Release | Priority |
|---|---|---|---|---:|---|---|
| US-01 | [#5](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/5) | Submit a compensation claim | FR-10, FR-11, FR-12 | 5 | R1 | Must |
| US-02 | [#6](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/6) | View the status of submitted claims | FR-13, FR-03 | 3 | R1 | Must |
| US-03 | [#7](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/7) | View team queue and take ownership | FR-20, FR-21, FR-32, BR-03, BR-04 | 5 | R1 | Must |
| US-04 | [#8](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/8) | Receive email notifications | FR-31, FR-33, NFR-06 | 2 | R1 | Must |
| US-05 | [#9](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/9) | Attach supporting documents | FR-14 | 3 | R2 | Should |
| US-06 | [#10](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/10) | Escalate overdue claims | FR-40–FR-42, BR-10–BR-13 | 8 | R2 | Should |
| US-07 | [#11](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/11) | Management dashboard (EPIC) | FR-50 | 13 (epic) | R3 | Could |
| US-08 | [#12](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/12) | Retrieve flight data and calculate suggested amount | FR-17, FR-28, BR-07 | 5 | R2 | Should |
| US-09 | [#13](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/13) | Evaluate claims, request information, approve/reject | FR-22, FR-23, §5.2, BR-01, BR-02, BR-05 | 5 | R1 | Must |
| US-10 | [#14](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/14) | Manage staff users, roles and teams | FR-02, FR-04, BR-06 | 3 | R1 | Must |
| US-11 | [#15](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/15) | Sign in with email and password | FR-01, NFR-07 | 3 | R1 | Must |
| US-12 | [#16](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/16) | Independent second approval above €400 | FR-24, FR-32, BR-06 | 8 | R1 | Must |
| US-13 | [#17](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/17) | Appeal a rejected claim | FR-13, FR-32, §5.2, BR-01 | 3 | R1 | Must |
| US-14 | [#18](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/18) | View approved claims, record payments and access history | FR-03, FR-22, FR-60, FR-61 | 3 | R1 | Must |

### 3.1 Acceptance criteria coverage

- US-01: 4 criteria — submission, input validation, unique reference/timestamp and routing.
- US-02: 4 criteria — own claims, claim information, privacy and restricted information.
- US-03: 4 criteria — queue ordering, claim ownership, single-owner/team restrictions and passenger-reply notification.
- US-04: 3 criteria — passenger email events, non-blocking failure and retry.
- US-05: 3 criteria — supported uploads, file limits and document permissions.
- US-06: 6 criteria — business-calendar deadlines, pause/resume, 80% warning, first-response escalation, decision escalation and director notification.
- US-07: 2 epic-level criteria — required dashboard indicators and director-only access. Detailed metric behavior is in child issues.
- US-08: 5 criteria — flight-data retrieval, manual fallback, BR-07 calculation, specification boundary examples and override justification.
- US-09: 6 criteria — request information, return from waiting, approval limits, rejection reasons, valid transitions and closed-claim immutability.
- US-10: 5 criteria — staff account/role management, team membership, minimum senior count, role permissions and passenger self-registration.
- US-11: 3 criteria — successful sign-in, invalid credentials and NFR-07 security.
- US-12: 6 criteria — proposal, independent same-team reviewer, return with comment, notifications, self-approval prevention and senior-proposer case.
- US-13: 5 criteria — eligible appeal, ineligible appeal, independent senior assignment, deadline reset/notification and closure after rejected appeal.
- US-14: 6 criteria — Finance worklist access, IBAN permissions, single payment, duplicate prevention, audit events and immutable history.

The README requires at least two Given/When/Then acceptance criteria for every story selected for Sprint 1. The stories currently exceed this minimum, subject to team review.


## 4. Dashboard epic decomposition — US-07

US-07 is the R3/Could dashboard epic from Section 10. It is decomposed into five smaller child stories, each with its own acceptance criteria and INVEST review.

| Child ID | GitHub Issue | Metric / capability | Traceability | Story Points |
|---|---|---|---|---:|
| US-07.1 | [#19](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/19) | Open claims by team and status | FR-50 | 3 |
| US-07.2 | [#20](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/20) | Average first-response and decision times | FR-50 | 3 |
| US-07.3 | [#21](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/21) | Percentage of decisions within deadline | FR-50 | 2 |
| US-07.4 | [#22](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/22) | Approval and appeal rates | FR-50 | 2 |
| US-07.5 | [#23](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/23) | Monthly amounts paid | FR-50 | 3 |
| | | **Child-story total** | | **13** |

The parent epic retains its original 13-point indicative estimate. For backlog totals, count the five child stories (13 SP) instead of counting the parent epic and its children together.

### 4.1 INVEST review

| Child story | Independent | Negotiable | Valuable | Estimable | Small | Testable |
|---|---|---|---|---|---|---|
| US-07.1 | Separate workload metric | Presentation can be refined | Shows current team workload | Based on claim team/status fields | Limited to open-claim counts | Excludes CLOSED claims |
| US-07.2 | Separate timing metric | Time ranges and filters can be refined | Measures handling speed | Uses recorded timestamps | Limited to two averages | Given/When/Then criteria define both averages |
| US-07.3 | Separate deadline metric | Eligible-claim rules can be refined | Measures service-target compliance | Uses deadline and decision timestamps | One percentage metric | Claims without a decision are excluded |
| US-07.4 | Separate outcome metrics | Denominators and filters can be refined | Shows approval and appeal outcomes | Uses decision and appeal records | Two related rates | Each rate has a defined denominator |
| US-07.5 | Separate payment metric | Month grouping/display can be refined | Shows compensation expenditure | Uses payment date and amount | One monthly aggregation | Approved but unpaid claims are excluded |

All five child issues contain their detailed user story, acceptance criteria and INVEST notes. Their current Story Points are also recorded in the issue descriptions. The Project **Points** field records the same estimates.

## 5. Must functional-requirement traceability

The assignment requires every Must FR to map to a story in P2, in addition to the WBS task mapping established in P1.

| Must FR | Story mapping | Coverage note |
|---|---|---|
| FR-01 | US-11 | Email/password authentication |
| FR-02 | US-10 | Role-based access |
| FR-03 | US-02, US-14 | Passenger/Finance claim visibility and IBAN restrictions |
| FR-04 | US-10 | Staff administration and minimum two active seniors per team |
| FR-10 | US-01 | Required claim submission fields |
| FR-11 | US-01 | Unique claim reference and timestamp |
| FR-12 | US-01 | Routing by claim type |
| FR-13 | US-02, US-13 | Passenger claim list and appeal |
| FR-20 | US-03 | Team queue ordering |
| FR-21 | US-03 | Claim acquisition |
| FR-22 | US-09, US-14 | Claim decisions and Finance payment registration |
| FR-23 | US-09 | Passenger/staff messages |
| FR-24 | US-12 | Four-eyes approval |
| FR-31 | US-04 | Passenger email notifications |
| FR-32 | US-03, US-12, US-13 | Handler, senior and appeal notifications |
| FR-33 | US-04 | Non-blocking email failure and retries |
| FR-60 | US-14 | Audit-event recording |
| FR-61 | US-14 | Authorized, immutable history |

**Coverage result: 18/18 Must FRs have at least one linked User Story.** This is a traceability assessment, not evidence that the system has been implemented or tested.

The [finalized P1 matrix](../d1-plan/requirements-coverage.md) maps all 18 Must FRs to WBS tasks and stories and lists verification tasks for all 12 R1 NFRs.


## 6. Backlog prioritization and estimation

### 6.1 Estimation scale

The backlog uses a relative Fibonacci scale:

**1, 2, 3, 5, 8, 13, 20 Story Points**

Story Points represent relative complexity, effort and uncertainty. The original 14 story estimates are retained from Section 10 of the official specification as the initial planning baseline. The five US-07 child stories are estimated separately after decomposition.

| Release | Scope | Story Points |
|---|---|---:|
| R1 | 10 Must user stories | 40 |
| R2 | 3 Should user stories | 16 |
| R3 | 5 dashboard child stories | 13 |
| **Total** | **18 deliverable user stories** | **69** |

The US-07 parent epic's 13 points are not added a second time to this total.

### 6.2 Backlog ordering — rationale for the first five stories

The initial order prioritizes the R1 foundation, dependencies and passenger/handler value:

1. **US-11 — Secure sign-in (#15, 3 SP):** authentication is the access prerequisite for all role-protected functionality and supports NFR-07.
2. **US-10 — Manage staff, roles and teams (#14, 3 SP):** role and team configuration is required for authorization, team routing and the independent same-team approval rule in BR-06.
3. **US-01 — Submit a compensation claim (#5, 5 SP):** this is the central passenger capability and creates the claim data used by the rest of the workflow.
4. **US-02 — View claim status (#6, 3 SP):** provides passenger self-service and applies the claim-ownership restrictions in FR-03.
5. **US-03 — Team queue and claim ownership (#7, 5 SP):** enables staff processing and enforces the single-owner and team restrictions in BR-03/BR-04.

US-04 follows these foundational stories because notifications depend on claim submission and subsequent claim events. US-09 follows the intake/queue flow; US-12 depends on the evaluation workflow; US-13 depends on rejection; and US-14 depends on approval and payment eligibility.

R2 stories follow R1 because they are Should requirements. R3 dashboard metrics follow R1/R2 because they depend on accumulated claim, decision and payment data.

### 6.3 Release point totals

- R1: 5 + 3 + 5 + 2 + 5 + 3 + 3 + 8 + 3 + 3 = **40 SP**.
- R2: 3 + 8 + 5 = **16 SP**.
- R3: 3 + 3 + 2 + 2 + 3 = **13 SP**.


## 7. Sprint and Release plan

P1 schedules 40 weekdays from 9 December 2026 through 2 February 2027, with no holiday exceptions. Acceptance (M4) is a zero-duration milestone on 3 February. The four GitHub iterations start two weekdays later than P1 execution. Sprint 4 includes M4 and ends on 4 February without extending the P1 work schedule.

| Iteration | Planned period | Sprint Goal | Stories | Planned points |
|---|---|---|---|---:|
| Sprint 1 | Dec 11–Dec 24, 2026 | Establish secure access and the first claim-intake capability | US-11 (#15), US-10 (#14), US-01 (#5) | **11** |
| Sprint 2 | Dec 25, 2026–Jan 07, 2027 | Enable passenger tracking, handler queue and notifications | US-02 (#6), US-03 (#7), US-04 (#8) | **10** |
| Sprint 3 | Jan 08–Jan 21, 2027 | Complete claim evaluation and the passenger appeal path | US-09 (#13), US-13 (#17) | **8** |
| Sprint 4 | Jan 22–Feb 04, 2027 | Complete independent second approval and Finance payment/history | US-12 (#16), US-14 (#18) | **11** |
| | | **R1 total** | **10 Must stories** | **40** |

### 7.1 Sprint 1 capacity and velocity calculation

The P1 WBS identifies four delivery resources: A (Senior Backend Developer), B (Backend Developer), C (Frontend Developer) and D (DevOps/Testing Engineer), each with 100% planned availability. The PM resource supports coordination and planning and is not counted as implementation capacity.

For a two-week sprint:

- Delivery resources: 4
- Working days: 10
- Planned availability: 100%
- Focus factor: 75% (planning allowance for coordination, reviews and non-delivery work)

**Effective capacity = 4 × 10 × 100% × 75% = 30 person-days.**

For the initial capacity forecast, use a conservative planning calibration of **2.5 effective person-days per Story Point**:

**Initial Sprint 1 velocity = 30 ÷ 2.5 = 12 Story Points.**

The [P1 Gantt](../d1-plan/flight-claims-r1.gan) assigns 25 person-days to A–D during 11–24 December, with no individual above 100% on any day. The 30 effective person-days represent estimated availability, while 25 measures scheduled work. The 12 SP forecast uses the team's planning assumptions. Recalibrate it using actual Sprint 1 throughput.

Sprint 1 contains 11 SP, leaving 1 SP of planned capacity for small integration, review and correction work.

### 7.2 Sprint 1 acceptance criteria

Each selected story already has detailed Given/When/Then acceptance criteria in its GitHub Issue. The following minimum criteria define the Sprint 1 scope:

**US-11 — Secure sign-in (#15, 3 SP)**
- **Given** an active user enters the correct email and password, **When** the sign-in form is submitted, **Then** the user is authenticated and receives access according to their role.
- **Given** a user enters invalid credentials or has an inactive account, **When** they attempt to sign in, **Then** access is denied without exposing sensitive account information.

**US-10 — Manage staff users, roles and teams (#14, 3 SP)**
- **Given** an administrator is authenticated, **When** they create, disable or change a staff account's role, **Then** the change is saved and the corresponding permissions apply.
- **Given** an administrator assigns a handler or senior reviewer to a team, **When** the change is saved, **Then** team membership and team-scoped access are updated.

**US-01 — Submit a compensation claim (#5, 5 SP)**
- **Given** a passenger supplies all valid required booking, flight, claim and beneficiary details, **When** they submit the claim, **Then** the system accepts and records it.
- **Given** one or more required fields are missing or invalid, **When** the passenger submits the form, **Then** submission is prevented and the fields requiring correction are identified.

### 7.3 Sprint 1 task breakdown — US-01

The following task issues have been created for US-01 (#5):

| Task issue | Task | Traceability |
|---|---|---|
| [#26](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/26) | Validate claim submission fields | FR-10, NFR-09 |
| [#27](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/27) | Generate claim reference and submission timestamp | FR-11 |
| [#28](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/28) | Route claims to the responsible team | FR-12, BR-04, BR-05 |
| [#29](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/29) | Protect beneficiary and IBAN data | FR-03, NFR-09, FR-60 |

Tasks #26–#29 are linked as sub-issues of US-01 (#5).

### 7.4 Release-to-sprint consistency

- Sprint 1–4 together cover all 10 R1 Must stories and their 40 SP.
- R2 stories US-05, US-06 and US-08 remain outside the R1 sprint plan.
- R3 dashboard work remains outside R1 and is represented by the US-07 child stories.
- Sprint 4 includes final integration, regression verification and R1 acceptance alongside US-12 and US-14.

## 8. Definition of Ready (DoR)

A story is Ready for Sprint Planning when:

- It has a clear user story, user/business value and a defined outcome.
- Its relevant FR, BR and applicable NFR references are recorded.
- Acceptance criteria are specific, observable and testable in Given/When/Then format.
- Positive and negative cases are covered, including relevant business-rule rejection scenarios.
- Roles, permissions, data constraints and dependencies are identified.
- Any external interface, timeout or state-transition dependency is understood.
- The story is sufficiently small and independently understandable for a sprint.
- The Product Owner has clarified open questions and the team has agreed an estimate.

**Status:** Agreed working baseline for Team 88. Formal PR approval remains separate.

## 9. Definition of Done (DoD)

A story is Done in the planned system when:

- All agreed acceptance criteria and applicable business rules are satisfied.
- The change preserves the story's FR/BR traceability and relevant NFR constraints.
- Required documentation, diagrams and verification notes are updated.
- The change is submitted through a Pull Request that references the issue using `Refs #N`; direct changes to `main` are not used.
- At least one other team member reviews and approves the Pull Request before merge.
- The Product Owner checks the acceptance criteria, accepts the story and is the only team role that closes the issue.

### R1 non-functional requirements to consider in the DoD

The requirements specification states that NFR-06 through NFR-16 and NFR-18 are checked at R1 delivery. Apply the relevant ones to each story and document how they will be verified:

| NFR | R1 completion consideration |
|---|---|
| NFR-06 | Email notifications are not lost during temporary SMTP unavailability and are retried for up to 24 hours. |
| NFR-07 | Communication uses HTTPS (TLS 1.2+); passwords are stored only as bcrypt or argon2 hashes. |
| NFR-08 | No high-severity OWASP Top 10 vulnerabilities remain at delivery. |
| NFR-09 | Across the UI and API, passengers see only their own claims. Finance sees only approved claims and cannot access attachments, messages or internal notes. Only Finance and the passenger concerned receive the IBAN. |
| NFR-10 | Personal data is stored within the EU under GDPR requirements; staff access to claims and attachments is audited. |
| NFR-11 | A new handler can use all claim-handling functions after two hours of training with no more than two errors per hour. |
| NFR-12 | A passenger can submit a claim in no more than three steps from the portal home page. |
| NFR-13 | The passenger portal conforms to WCAG 2.1 AA. |
| NFR-14 | The web application supports the two latest versions of Chrome, Firefox, Edge and Safari, and screens from 360 px wide. |
| NFR-15 | Automated tests cover at least 80% of new code. |
| NFR-16 | Each service runs in a container and the whole system starts locally with one command. |
| NFR-18 | Changes to the main branch pass automated CI build, tests and security checks before deployment. |

The [final delivery criteria](../d1-plan/specification-review.md#final-delivery-criteria) cover NFR-01 through NFR-05 and NFR-17. These include response times, capacity, availability, zero-downtime deployment and system-wide observability. Every HTTP request must be logged with a correlation ID, with metrics for latency, error rate and queue size.

**Coursework limitation:** The assignment deliverables are primarily design documents. The DoD above describes the planned system's completion standard; it must not be presented as evidence that implementation, automated tests, coverage checks or CI have actually been executed.

**Status:** Agreed working baseline for Team 88. Formal PR approval remains separate.


## 10. GitHub Project setup and remaining configuration

**Project:** [Flight Claims Management System — Product Backlog & Sprint Planning](https://github.com/users/SaraMiljkovic/projects/4/views/1)

The Project board currently contains the 14 original stories and five US-07 child stories. The visible board includes the Points, Release and Sprint fields, four two-week iterations (Sprint 1–4), and the US-07 child hierarchy under epic #11.

Team 88 checked the following board settings:

- Points for #19–#23 are 3, 3, 2, 2 and 3 respectively.
- Sprint 1 includes US-11 (#15), US-10 (#14) and US-01 (#5). Its goal is defined in §7.
- Status values are Backlog, Ready, In Progress, Review, Acceptance and Done.
- Adding an item sets Backlog. Closing an item sets Done. Merging a PR does not mark the issue Done.

The [PR template](../../.github/pull_request_template.md) and §9 require peer approval even when branch protection is unavailable. The Product Owner closes issues after acceptance.

## 11. P2 checklist

- [x] Record all 14 original specification stories with FR/BR references, baseline points and release.
- [x] Create 14 GitHub Issues with Given/When/Then acceptance criteria.
- [x] Decompose US-07 into five child stories with two acceptance criteria and INVEST review.
- [x] Update child-story issue descriptions with independent points: 3, 3, 2, 2 and 3.
- [x] Nest US-07.1–US-07.5 under parent epic #11 in the Project hierarchy.
- [x] Map all 18 Must FRs to at least one User Story and WBS task.
- [x] Record the rationale for ordering the first five backlog stories.
- [x] Prepare the four-iteration R1 sprint map and Sprint Goals.
- [x] Calculate an initial Sprint 1 capacity forecast of 12 SP from the P1 WBS assumptions.
- [x] Select Sprint 1 stories totalling 11 SP.
- [x] Define at least two Given/When/Then acceptance criteria for each Sprint 1 story.
- [x] Create task issues #26–#29 for US-01.
- [x] Add the GitHub Project URL to the repository README and this document.
- [x] Document the DoR and DoD, linked to the applicable R1 NFRs.
- [x] Add the PR template requiring `Refs #N` and peer approval.
- [x] Create Points, Release and two-week Sprint fields; Sprint 1–4 are present.
- [x] Record Points, assign Sprint 1 stories and link #26–#29 under #5.
- [x] Check Status values and workflow rules.
- [x] Review estimates, priority, sprint selection and capacity against P1 with the second team member.
- [x] Agree on the DoR and DoD and document the PR-only approval rule.
- [ ] Confirm the Sprint 1 goal shown in GitHub matches §7.
- [ ] Complete the review and approval of [PR #25](https://github.com/SaraMiljkovic/flight-claims-management-system/pull/25) for [issue #24](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/24).
- [ ] Before submission, make the repository private, verify Project privacy and linkage, and confirm team Write access and instructor Read access.
- [ ] Tag the accepted P2 merge commit as `d2`.
