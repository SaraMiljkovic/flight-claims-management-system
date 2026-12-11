# P2 — Product Backlog & Sprint 1

**GitHub Project:** [Flight Claims Management System — Product Backlog & Sprint Planning](https://github.com/users/SaraMiljkovic/projects/4/views/1)  
**Repository:** [SaraMiljkovic/flight-claims-management-system](https://github.com/SaraMiljkovic/flight-claims-management-system)  
**Project status:** The board has been created. Its repository link, privacy, access, fields and workflows still require verification in GitHub Projects.

## 1. Purpose and source baseline

This document records the Product Backlog for the Flight Claims Management System. It is based on Section 10 of the official requirements specification and the P2 acceptance criteria in the assignment README.

The official specification remains unchanged. Its 14 initial user stories, original indicative points and release assignments are retained as the baseline. Detailed acceptance criteria below clarify observable behavior using FR, BR and claim-lifecycle rules. Any refinement or proposed decomposition is explicitly identified.

The original 14 stories retain the indicative Story Points from Section 10 as the initial planning baseline. The US-07 dashboard epic is decomposed into five independently estimated child stories. The backlog order, sprint allocation and capacity assumptions are documented below and remain subject to the team's review.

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

All five child issues contain their detailed user story, acceptance criteria and INVEST notes. Their current Story Points are also recorded in the issue descriptions. The corresponding **Points** values still need to be entered in the GitHub Project custom field.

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

The P1 coverage matrix at `docs/d1-plan/requirements-coverage.md` already contains the Story column and maps all 18 Must FRs to stories. The mapping remains a draft pending review by both team members.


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

R1 covers eight weeks / 40 working days. The GitHub Project is configured with four two-week iterations:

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

This is a capacity-based planning estimate, not a universal conversion between hours and Story Points. It should be checked against the finalized P1 Gantt/resource loading and recalibrated using the team's actual Sprint 1 throughput.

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

These task issues reference US-01 as their parent story. The GitHub parent/child relationship must be linked from the US-01 issue using the Sub-issues control so that they appear as actual sub-issues in the project hierarchy.

### 7.4 Release-to-sprint consistency

- Sprint 1–4 together cover all 10 R1 Must stories and their 40 SP.
- R2 stories US-05, US-06 and US-08 remain outside the R1 sprint plan.
- R3 dashboard work remains outside R1 and is represented by the US-07 child stories.
- Sprint 4 includes final integration, regression verification and R1 acceptance alongside US-12 and US-14.

## 8. Proposed Definition of Ready (DoR)

A story is Ready for Sprint Planning when:

- It has a clear user story, user/business value and a defined outcome.
- Its relevant FR, BR and applicable NFR references are recorded.
- Acceptance criteria are specific, observable and testable in Given/When/Then format.
- Positive and negative cases are covered, including relevant business-rule rejection scenarios.
- Roles, permissions, data constraints and dependencies are identified.
- Any external interface, timeout or state-transition dependency is understood.
- The story is sufficiently small and independently understandable for a sprint.
- The Product Owner has clarified open questions and the team has agreed an estimate.

**Status:** Written proposal; both team members must review and approve it before it is treated as the team's agreed DoR.

## 9. Proposed Definition of Done (DoD)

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
| NFR-09 | Passenger data is isolated; Finance access and IBAN visibility follow the specified restrictions. |
| NFR-10 | Personal data is stored within the EU under GDPR requirements; staff access to claims and attachments is audited. |
| NFR-11 | A new handler can use all claim-handling functions after two hours of training with no more than two errors per hour. |
| NFR-12 | A passenger can submit a claim in no more than three steps from the portal home page. |
| NFR-13 | The passenger portal conforms to WCAG 2.1 AA. |
| NFR-14 | The web application supports the two latest versions of Chrome, Firefox, Edge and Safari, and screens from 360 px wide. |
| NFR-15 | Automated tests cover at least 80% of new code. |
| NFR-16 | Each service runs in a container and the whole system starts locally with one command. |
| NFR-18 | Changes to the main branch pass automated CI build, tests and security checks before deployment. |

NFR-01 through NFR-05 and NFR-17 are specified for final delivery rather than the R1 checkpoint, so they are not treated as R1 completion gates here.

**Coursework limitation:** The assignment deliverables are primarily design documents. The DoD above describes the planned system's completion standard; it must not be presented as evidence that implementation, automated tests, coverage checks or CI have actually been executed.

**Status:** Written proposal; both team members must review and approve it before it is treated as the team's agreed DoD.

## 10. GitHub Project setup — remaining configuration

**Project:** [Flight Claims Management System — Product Backlog & Sprint Planning](https://github.com/users/SaraMiljkovic/projects/4/views/1)

The board has been created by the team. The following settings cannot be verified through the repository files and must be checked directly in GitHub Projects:

- Confirm that the Project is linked to this repository and is **Private**.
- Invite the other team member with Write access and the instructor with at least Read access.
- Add fields: Points, Release and Sprint (two-week iteration).
- Configure Status values: Backlog, Ready, In Progress, Review, Acceptance, Done.
- Configure Item added → Backlog and Item closed → Done.
- Disable the Pull request merged → Done workflow.
- Add all 14 initial stories and the five US-07 child stories.
- Set the child-story Points custom field values: #19 = 3, #20 = 3, #21 = 2, #22 = 2, #23 = 3.
- Configure the formal US-07 parent/child relationship if supported by the Project interface.
- Add US-11 (#15), US-10 (#14) and US-01 (#5) to Sprint 1; set the Sprint Goal and keep the 11 SP selection within the 12 SP capacity forecast.
- Add Sprint 1 tasks #26–#29 as actual sub-issues under US-01 (#5) using the GitHub Sub-issues control.
- Ensure branch protection on `main` requires one approval. If this is unavailable, retain the PR-only rule and mandatory approval in the DoD.
- Use the repository PR template at `.github/pull_request_template.md`.
- Complete at least one issue → branch → Pull Request → review → approval workflow.
- Create Git tag `d2` only after the deliverable is complete.

**Repository visibility warning:** GitHub currently reports this repository as **Public**, while the P2 instructions require a **Private** repository. Change its visibility to Private before submission. The Project must also be Private.

### Sprint planning and capacity — currently blocked

R1 is an eight-week / 40-working-day plan, corresponding to four two-week iterations. However, the current repository contains a draft WBS, not the approved P1 GanttProject schedule/baseline. The WBS itself says task durations, dependencies, workload and resource conflicts remain to be planned. Its listed hypothetical resources at 100% availability are not enough on their own to establish the Sprint 1 capacity calculation.

Therefore, the Sprint 1 velocity, story allocation and Sprint Goal are intentionally left pending. They must be derived from the completed P1 Gantt/resource-load data and the team's agreed estimates; no sample velocity is copied and no unsupported point total is assumed.

## 11. Remaining P2 checklist

- [x] Record all 14 initial specification stories.
- [x] Create 14 GitHub Issues with FR/BR references, original points and release.
- [x] Add Given/When/Then acceptance criteria to all 14 issues.
- [x] Create five proposed child issues for the US-07 dashboard epic.
- [x] Correct child-story references to parent epic #11.
- [x] Map all 18 Must FRs to at least one User Story.
- [x] Add the Story column to the P1 requirements-coverage matrix (team review still pending).
- [x] Create the GitHub Project board and record its URL.
- [x] Add the Project URL to the repository README and this document.
- [x] Write proposed DoR and DoD, including applicable R1 NFRs.
- [x] Add a Pull Request template with `Refs #N`.
- [ ] Change repository visibility from Public to Private.
- [ ] Verify that the GitHub Project is linked to this repository and is Private.
- [ ] Invite the other team member (Write) and instructor (at least Read) to the Project.
- [ ] Configure Points, Release and two-week Sprint iteration fields.
- [ ] Configure Status values and the two required workflows; disable Pull request merged → Done.
- [ ] Add all 19 Issues to the Project and configure US-07 parent/child links.
- [x] Record a Fibonacci estimation baseline for all original stories and independently estimate the five US-07 child stories.
- [x] Record the rationale for ordering the first five backlog stories.
- [x] Prepare a four-iteration R1 sprint map and a capacity-based initial Sprint 1 velocity calculation.
- [x] Select Sprint 1 stories totalling 11 SP against the 12 SP capacity forecast and define the Sprint Goal.
- [x] Create task issues #26–#29 for US-01.
- [ ] Review and confirm the estimates, backlog order, capacity assumptions and Sprint 1 selection with the second team member.
- [ ] Validate the capacity forecast against the finalized P1 Gantt/resource-load baseline.
- [ ] Set the child-story Points values in the GitHub Project custom field.
- [ ] Add Sprint 1 stories to the Sprint 1 iteration in GitHub Projects.
- [ ] Link task issues #26–#29 as actual sub-issues under US-01 (#5).
- [ ] Obtain team approval of the proposed DoR and DoD.
- [ ] Configure one-approval branch protection on `main`, or document the PR-only fallback in the DoD.
- [ ] Complete at least one issue → branch → PR → review → approval example.
- [ ] Create Git tag `d2` after final team review.

**Current boundary:** The backlog estimate baseline, first-five ordering rationale, Sprint 1 capacity forecast, four-sprint R1 map, Sprint 1 Goal, acceptance criteria and US-01 task issues are documented. The team must confirm the planning assumptions, validate capacity against the finalized P1 Gantt, enter the child-story Points values in the Project, add Sprint 1 items and link #26–#29 as actual sub-issues. Project privacy/access, DoR/DoD approval, peer review and the final `d2` tag also remain to be completed.

## 12. References

- Official requirements: `6_flight_claims_requirements.pdf`, especially Sections 2–10.
- Assignment instructions: `README.pdf`, P2 acceptance criteria.
- P1 traceability: `docs/d1-plan/requirements-coverage.md`.
- P1 WBS: `docs/d1-plan/wbs.md`.
