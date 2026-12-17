# P2 — Product Backlog & Sprint 1

**GitHub Project:** [Flight Claims Management System — Product Backlog & Sprint Planning](https://github.com/users/SaraMiljkovic/projects/4/views/1)  
**Repository:** [SaraMiljkovic/flight-claims-management-system](https://github.com/SaraMiljkovic/flight-claims-management-system)  
**Project status:** The board has been created and displays Title, Status, Release, Points and Sprint fields. Four two-week sprint iterations are present. The team has checked the workflow rules. Board configuration is recorded from the previous baseline; current access, field values and iteration settings require direct verification. This refinement (Refs #36) is provisional until P1 issue #35 is accepted.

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
- US-03: 6 criteria — queue ordering, claim ownership, single-owner/team restrictions and passenger-reply notification.
- US-04: 3 criteria — passenger email events, non-blocking failure and retry.
- US-05: 3 criteria — supported uploads, file limits and document permissions.
- US-06: 6 criteria — business-calendar deadlines, pause/resume, 80% warning, first-response escalation, decision escalation and director notification.
- US-07: 2 epic-level criteria — required dashboard indicators and director-only access. Detailed metric behavior is in child issues.
- US-08: 5 criteria — flight-data retrieval, manual fallback, BR-07 calculation, specification boundary examples and override justification.
- US-09: 7 criteria — request information, return from waiting, approval limits, rejection reasons, valid transitions and closed-claim immutability.
- US-10: 5 criteria — staff account/role management, team membership, minimum senior count, role permissions and passenger self-registration.
- US-11: 3 criteria — successful sign-in, invalid credentials and NFR-07 security.
- US-12: 7 criteria — proposal, independent same-team reviewer, return with comment, notifications, self-approval prevention and senior-proposer case.
- US-13: 7 criteria — eligible appeal, ineligible appeal, independent senior assignment, deadline reset/notification and closure after rejected appeal.
- US-14: 7 criteria — Finance worklist access, IBAN permissions, single payment, duplicate prevention, audit events and immutable history.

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

The parent epic retains its original 13-point indicative estimate in its description only. Its Project Points field must be empty (not an additional 13 SP); count only the five children. Verify the field directly in the Project before acceptance.

### 4.1 INVEST review

| Child story | Independent | Negotiable | Valuable | Estimable | Small | Testable |
|---|---|---|---|---|---|---|
| US-07.1 | Separate workload metric | Presentation can be refined | Shows current team workload | Based on claim team/status fields | Limited to open-claim counts | Excludes CLOSED claims |
| US-07.2 | Separate timing metric | Time ranges and filters can be refined | Measures handling speed | Uses recorded timestamps | Limited to two averages | Given/When/Then criteria define both averages |
| US-07.3 | Not independent: depends on US-06 (FR-40–FR-42) for deadline calculation | Eligible-claim rules can be refined | Measures service-target compliance | Uses deadline and decision timestamps | One percentage metric | Claims without a decision are excluded |
| US-07.4 | Separate outcome metrics | Denominators and filters can be refined | Shows approval and appeal outcomes | Uses decision and appeal records | Two related rates | Each rate has a defined denominator |
| US-07.5 | Separate payment metric | Month grouping/display can be refined | Shows compensation expenditure | Uses payment date and amount | One monthly aggregation | Approved but unpaid claims are excluded |

All five child issues contain their detailed user story, acceptance criteria and INVEST notes. Their current Story Points are also recorded in the issue descriptions. The Project **Points** fields should record these estimates; verify the current board values before acceptance. US-07.3 must follow US-06 in the backlog because its metric depends on the applicable decision deadline and decision timestamp.

## 5. Must functional-requirement traceability

The assignment requires every Must FR to map to a story in P2, in addition to the WBS task mapping established in P1.

| Must FR | P1 WBS tasks | Story mapping | Coverage note |
|---|---|---|---|
| FR-01 | 4.1.1, 4.1.5 | US-11 | Email/password authentication |
| FR-02 | 4.1.2 | US-10 | Role-based access |
| FR-03 | 4.1.3, 4.6.1 | US-02, US-14 | Passenger/Finance claim visibility and IBAN restrictions |
| FR-04 | 4.1.4, 4.1.5 | US-10 | Staff administration and minimum two active seniors per team |
| FR-10 | 4.2.1, 4.2.4 | US-01 | Required claim submission fields |
| FR-11 | 4.2.2 | US-01 | Unique claim reference and timestamp |
| FR-12 | 4.2.3 | US-01 | Routing by claim type |
| FR-13 | 4.2.4, 4.2.5 | US-02, US-13 | Passenger claim list and appeal |
| FR-20 | 4.3.1, 4.3.5 | US-03 | Team queue ordering |
| FR-21 | 4.3.2 | US-03 | Claim acquisition |
| FR-22 | 4.3.3, 4.3.5, 4.6.1–4.6.3 | US-09, US-14 | Claim decisions and Finance payment registration |
| FR-23 | 4.3.4, 4.3.5 | US-09 | Passenger/staff messages |
| FR-24 | 4.4.1–4.4.4 | US-12 | Four-eyes approval |
| FR-31 | 4.5.1 | US-04 | Passenger email notifications |
| FR-32 | 4.5.2 | US-03, US-12, US-13 | Handler, senior and appeal notifications |
| FR-33 | 4.5.3 | US-04 | Non-blocking email failure and retries |
| FR-60 | 4.7.1, 4.7.2 | US-14 | Audit-event recording |
| FR-61 | 4.7.2, 4.7.3 | US-14 | Authorized, immutable history |

**Coverage result: 18/18 Must FRs have at least one linked User Story.** This is a traceability assessment, not evidence that the system has been implemented or tested.

Shared lifecycle work also includes WBS 4.8.1 (US-09) and 4.8.2 (US-13); audit and notification behavior is cross-cutting and must be integrated with each relevant story, not deferred until Finance.

The [current P1 matrix](../d1-plan/requirements-coverage.md) maps all 18 Must FRs to WBS tasks and stories and lists verification tasks for all 12 R1 NFRs.


## 6. Backlog prioritization and estimation

### 6.1 Estimation scale

The backlog uses a relative Fibonacci scale:

**1, 2, 3, 5, 8, 13, 20 Story Points**

Story Points represent relative complexity, effort and uncertainty. The original 14 story estimates are retained from Section 10 of the official specification as the initial planning baseline. The five US-07 child stories are estimated separately after decomposition. US-01 (5 SP) is the reference story. Relative comparisons: US-11/10/02/13/14 (3 SP) are narrower workflows; US-03 and US-09 (5 SP) have concurrency or lifecycle validation comparable to intake; US-04 (2 SP) is narrower but depends on the shared outbox; US-12 (8 SP) is more uncertain because of independent same-team approval, race prevention and return paths. US-05 (3), US-08 (5), and US-06 (8) reflect increasing integration and deadline complexity. These are proposed justifications retaining the specification estimates, not evidence of a new planning-poker session. Confirm them with the team.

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

**Provisional refinement (Refs #36; depends on #35).** The current P1 baseline schedules 40 weekdays from 9 December 2026 to 2 February 2027, assumes no public holiday exceptions, and records zero-duration acceptance M4 on 3 February. M1: 15 Dec; M2: 23 Dec; M3: 21 Jan. The four iterations below are proposed to align with the P1 calendar, replacing the previous two-day offset. The final board configuration must follow the accepted revised P1.

| Iteration | Planned period | Goal / phase | Stories targeted for functional completion | Points |
|---|---|---|---|---:|
| Sprint 0 | Dec 9–22 | Planning, architecture, infrastructure | No functional stories | 0 |
| Sprint 1 | Dec 23–Jan 5 | Secure access, submission and passenger tracking | US-11 (#15), US-10 (#14), US-01 (#5), US-02 (#6) | 14 |
| Sprint 2 | Jan 6–19 | Queue, notifications, independent approval; evaluation in progress | US-03 (#7), US-04 (#8), US-12 (#16) | 15 |
| Sprint 3 | Jan 20–Feb 2 | Complete evaluation, appeal/closure and Finance/history; integration, verification and rollout | US-09 (#13), US-13 (#17), US-14 (#18) | 11 |
| | | **R1 total** | **10 Must stories** | **40** |

M2 overlaps Sprint 1 by one day; intake WBS 4.2.1–4.2.4 runs Dec 25–Jan 1. Queue and decision UI WBS 4.3.5 spans Jan 7–11, and four-eyes work 4.4.1–4.4.4 spans Jan 7–18. Finance/history work finishes Jan 20. Automatic transitions 4.8.1–4.8.2 are currently scheduled Jan 19–20, so US-09's full timeout behavior and final integrated acceptance carry into Sprint 3; no partial story points are earned. US-13 closure must also be completed by M3. All implementation must finish by M3 (Jan 21); M4 is a separate acceptance milestone immediately after the final iteration. Stories may begin in earlier iterations than their planned completion; actual acceptance and earned velocity depend on DoD, not the table. Final tests, training and deployment follow M3. Recheck all dates, dependencies and resource capacity after #35; do not treat this proposal as an approved commitment.

### 7.1 Sprint 1 capacity and velocity calculation

Four delivery resources A–D are each planned at 100%; PM is excluded. Under the existing weekday-only P1 calendar, a two-week iteration has 10 workdays per person. Reserve one day per developer for Scrum events and 20% of the remaining capacity for non-story work:

- Gross capacity: 4 × 10 = 40 person-days.
- After Scrum events: 40 − 4 = 36 person-days.
- Effective capacity: 36 × 0.8 = 28.8 person-days.

Reference US-01 (#5, 5 SP) uses the current Gantt leaf durations: 4.2.1 validation/submission (B, 2 days), 4.2.2 numbering (B, 1 day), 4.2.3 routing (B, 1 day), 4.2.4 portal screens (C, 2 days, shared with US-02). Gross related effort is 6 person-days. As a conservative calibration, attribute the full shared screen task plus 1 day of story-level verification/review allowance (proposed, not an additional Gantt task), giving 7 person-days / 5 SP = 1.4 person-days/SP. Shared authorization and release-wide QA are not charged repeatedly to every story.

Theoretical capacity: 28.8 / 1.4 ≈ 20.6 SP. Proposed initial forecast: **20 SP**, rounded down, subject to team confirmation and per-resource schedule checks. Sprint 1 targets 14 SP; Sprint 2 targets 15 SP. US-09 starts earlier but is counted in Sprint 3 due to its timeout dependency. Sprint 3 targets 11 SP and includes release QA. The point forecast does not prove that the Gantt or individual resource loads fit; validate against the revised P1 and actual throughput. No implemented velocity is claimed.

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

**US-02 — View claim status (#6, 3 SP)**
- **Given** an authenticated passenger has submitted claims, **When** they open their claim list, **Then** only their own claims are shown with status, latest update and approved amount if available.
- **Given** a passenger requests another passenger's claim via UI or API, **When** authorization is checked, **Then** access is denied and no claim information is disclosed (FR-03, NFR-09).

Additional Sprint 1 checks from the linked issues: US-10 must reject any change leaving fewer than two active seniors per team and support passenger self-registration; US-01 must assign a unique reference/timestamp and route by claim type; US-11 must use HTTPS and password hashing (NFR-07).

### 7.3 Sprint 1 task breakdown — US-01

The following task issues have been created for US-01 (#5):

| Task issue | Task | Traceability |
|---|---|---|
| [#26](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/26) | Validate claim submission fields | FR-10, NFR-09 |
| [#27](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/27) | Generate claim reference and submission timestamp | FR-11 |
| [#28](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/28) | Route claims to the responsible team | FR-12, BR-04, BR-05 |
| [#29](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/29) | Protect beneficiary and IBAN data | FR-03, NFR-09, FR-60 |

Tasks #26–#29 exist and reference US-01 (#5). Verify actual GitHub sub-issue links. For estimation, #26–#28 correspond to WBS 4.2.1–4.2.3; #29 is shared authorization/audit work (4.1.3, 4.7.2). The portal task 4.2.4 and verification/review are included in the reference estimate above; no additional issue or effort is claimed as already approved.

### 7.4 Release-to-sprint consistency

- Sprint 0–3 together cover all 10 R1 Must stories and their 40 SP; Sprint 0 has no functional stories.
- R2 stories US-05, US-06 and US-08 remain outside the R1 sprint plan.
- R3 dashboard work remains outside R1 and is represented by the US-07 child stories.
- Sprint 3 includes remaining implementation through M3, then integration, regression verification and rollout. M4 is the acceptance milestone after the iteration. Revalidate after #35.

## 8. Definition of Ready (DoR)

A story is Ready for Sprint Planning when:

- It has a clear user story, user/business value and a defined outcome.
- Its relevant FR, BR and applicable NFR references are recorded.
- At least two acceptance criteria are specific, observable and testable in Given/When/Then format, reviewed with the PO.
- Positive and negative cases are covered, including relevant business-rule rejection scenarios.
- Roles, permissions, data constraints and dependencies are identified.
- Any external interface, timeout or state-transition dependency is understood.
- The story is sufficiently small for one sprint (normally ≤ 8 SP). Any unresolved external dependency must be documented and must not jeopardize the Sprint Goal; otherwise the story stays in Backlog.
- The Product Owner has clarified open questions and the team has agreed an estimate.

**Status:** Proposed refined baseline for Team 88. Team confirmation and formal PR approval remain pending.

## 9. Definition of Done (DoD)

A story is Done in the planned system when:

- All agreed acceptance criteria and applicable business rules are satisfied, with passing verification evidence for each criterion in the hypothetical implementation.
- The change preserves the story's FR/BR traceability and relevant NFR constraints.
- Required documentation, diagrams and verification notes are updated. In the hypothetical implementation, automated tests cover at least 80% of new code, CI build/tests/security checks pass, and new endpoints have authorization tests. New screens are checked for bilingual content and accessibility. Release-level NFR checks are scheduled in P1, not falsely claimed as executed for coursework.
- The change is submitted through a Pull Request that references the issue using `Refs #N`; direct changes to `main` are not used.
- At least one other team member reviews and approves the Pull Request before merge.
- The instructor acts as project PO for acceptance; the student-team PO records acceptance and is the only team role that closes the issue. Merge is not equivalent to acceptance.

### R1 non-functional requirements to consider in the DoD

The requirements specification states that NFR-06 through NFR-16 and NFR-18 are checked at R1 delivery. Apply the relevant ones to each story and document how they will be verified:

| NFR | R1 completion consideration |
|---|---|
| NFR-06 | Email notifications are not lost during temporary SMTP unavailability and are retried for up to 24 hours. |
| NFR-07 | Communication uses HTTPS (TLS 1.2+); passwords are stored only as bcrypt or argon2 hashes. |
| NFR-08 | No high-severity OWASP Top 10 vulnerabilities remain at delivery. |
| NFR-09 | Across the UI and API, passengers see only their own claims. Finance sees only APPROVED claims or CLOSED claims with recorded payment, and cannot access attachments, messages or internal notes. Only Finance and the passenger concerned receive the IBAN. |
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

**Status:** Proposed refined baseline for Team 88. Team confirmation and formal PR approval remain pending.


## 10. GitHub Project setup and remaining configuration

[GitHub Project](https://github.com/users/SaraMiljkovic/projects/4/views/1). The previous baseline records the existing fields, four iterations and workflow rules. Current live Project settings were not independently verified in this refinement.

After #35 is accepted, reconcile iteration dates/names, Sprint Goal and story assignments with §7; remove the parent epic #11 Points value while retaining the original estimate in its description; verify child points, sub-issue links #19–#23 and #26–#29, statuses, privacy, repository linkage and access. Update stale issue-body sprint and estimation metadata only after team confirmation. Verify workflows Item added → Backlog, Item closed → Done, and PR merged disabled. The repository must be private before submission. No board or issue edits are implied by this documentation change.

## 11. P2 checklist

- [x] All 14 original stories and 18 Must FR mappings documented; five dashboard children documented.
- [x] Original P2 PR #25 merged and issue #24 closed; existing annotated tag `d2` verified. Preserve the tag unchanged.
- [x] Reference story, provisional capacity calculation, epic counting rule, INVEST dependency and DoR/DoD documented.
- [x] Proposed sprint map and Sprint 1 acceptance criteria documented against the current P1 baseline.
- [ ] Validate against the accepted revised P1 (#35), including calendar, milestones, resource loads and the 4.8.2 duration discrepancy.
- [ ] Confirm estimates and sprint plan with the team; reconcile issue descriptions and Project fields.
- [ ] Verify actual sub-issue relationships, Sprint Goal, Project workflows, privacy and access. Confirm repository is private before submission.
- [ ] Review and approve the refinement PR (Refs #36); close #36 only after acceptance. Do not move `d2`.

## 12. Issue-level follow-up and refinement decisions

The existing story catalogue matches the 14-story baseline in the supplied specification (§10); the complete v1.5 text has not been independently confirmed. The following acceptance-criteria clarifications have been synchronized to GitHub issue bodies as part of #36:

| Issue | Clarification |
|---|---|
| #7 / US-03 | Test simultaneous acquisition: only one owner; cover FR-32 owner notification for assignment and passenger replies. |
| #13 / US-09 | Include BR-05 same-team type changes in R1, with justification; automatic return after 30 calendar days, and no direct closure. |
| #16 / US-12 | Require a different same-team senior for both confirmation and return; reject out-of-range amounts (FR-22); record decision actor and timestamp. |
| #17 / US-13 | R1 includes appeal, assignment, notification and automatic closure; actual deadline recalculation belongs to R2 (FR-40). Include closure after 30 days without appeal and withdrawal-related closure. |
| #18 / US-14 | Audit IBAN change event without old/new values; Finance IBAN access only on eligible claims; history authorized by role. |
| #21 / US-07.3 | Explicit dependency on US-06 (#10); deadline metric remains R3. |
| #11 / US-07 | Parent estimate 13 is descriptive only; Project Points empty. |

No new scope, story points or historical tags have been changed. The 40/16/13 totals describe the original §10 stories and dashboard decomposition, not every possible later-release requirement. Remaining Should/Could requirements should be refined before their respective release planning. This is a coursework design baseline, not evidence of running software or executed tests.
