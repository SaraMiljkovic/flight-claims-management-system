# P2 — Product Backlog & Sprint 1

**GitHub Project:** [Flight Claims Management System — Product Backlog & Sprint Planning](https://github.com/users/SaraMiljkovic/projects/4/views/1)  
**Repository:** [SaraMiljkovic/flight-claims-management-system](https://github.com/SaraMiljkovic/flight-claims-management-system)  
**Project status:** The board has been created. Its repository link, privacy, access, fields and workflows still require verification in GitHub Projects.

## 1. Purpose and source baseline

This document records the Product Backlog for the Flight Claims Management System. It is based on Section 10 of the official requirements specification and the P2 acceptance criteria in the assignment README.

The official specification remains unchanged. Its 14 initial user stories, original indicative points and release assignments are retained as the baseline. Detailed acceptance criteria below clarify observable behavior using FR, BR and claim-lifecycle rules. Any refinement or proposed decomposition is explicitly identified.

**Important distinction:** the initial story points shown below come from the specification. They are not yet team-agreed estimates. Sprint allocation and velocity remain pending capacity review with the P1 Gantt/WBS.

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

US-07 is the R3/Could epic from Section 10. Five child issues have been created to separate its required metrics. They are proposals for refinement and independent team estimation.

| Child ID | GitHub Issue | Metric / capability | Traceability | Points |
|---|---|---|---|---|
| US-07.1 | [#19](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/19) | Open claims by team and status | FR-50 | TBD |
| US-07.2 | [#20](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/20) | Average first-response and decision times | FR-50 | TBD |
| US-07.3 | [#21](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/21) | Percentage of decisions within deadline | FR-50 | TBD |
| US-07.4 | [#22](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/22) | Approval and appeal rates | FR-50 | TBD |
| US-07.5 | [#23](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/23) | Monthly amounts paid | FR-50 | TBD |

Each child issue contains its own user story, two acceptance criteria and an initial INVEST review. The children are not yet team-approved estimates. The original 13 points belong to the epic baseline and must not be copied to every child.

**Relationship note:** the child issue descriptions reference parent epic #11. The parent/child hierarchy must also be configured in GitHub Projects if the available project interface supports it.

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

The initial ordering follows the release and MoSCoW classification in the official specification: R1 Must stories precede R2 Should and R3 Could work. This is a release-based starting order, not a completed team prioritization exercise.

The team must still:
- Review the order of the R1 stories, particularly US-12 (BR-06 four-eyes approval).
- Record either one Planning Poker round or a rationale for the top five stories.
- Agree final story points as a team.
- Keep the specification's original points separate from the team's estimates.
- Estimate the dashboard child stories independently.

## 7. Sprint and Release plan

R1 is an eight-week / 40-working-day plan in the assignment materials. With two-week iterations, the planning structure is four R1 sprints.

| Iteration | Planned period | Sprint Goal | Selected stories | Status |
|---|---|---|---|---|
| Sprint 1 | Weeks 1–2 | To be agreed after capacity and dependency review | TBD | Not planned |
| Sprint 2 | Weeks 3–4 | TBD | TBD | Not planned |
| Sprint 3 | Weeks 5–6 | TBD | TBD | Not planned |
| Sprint 4 | Weeks 7–8 | TBD | TBD | Not planned |

The P1 Gantt/WBS, resource availability and task dependencies must be used to decide the actual story-to-sprint allocation. Do not assign R2/R3 stories to R1 merely to fill a sprint.

### 7.1 Sprint 1 velocity calculation

**Status: Pending P1 capacity data and team confirmation.**

Velocity must be calculated from the available project-team capacity, adjusted for availability and the two-week iteration. The Helpdesk example's velocity must not be copied. The team must record the calculation and ensure the selected Sprint 1 stories fit it.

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
- Configure the formal US-07 parent/child relationship if supported by the Project interface.
- Create Sprint 1 only after the team has agreed estimates and the P1 capacity calculation; add a Sprint Goal, stories within velocity and tasks/sub-issues for at least one story.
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
- [ ] Review stories and acceptance criteria with the second team member.
- [ ] Complete team estimation / Planning Poker or record the top-five prioritization rationale.
- [ ] Complete and review the P1 Gantt/resource-load plan.
- [ ] Allocate the four R1 iterations consistently with the P1 Gantt.
- [ ] Calculate Sprint 1 velocity from actual capacity and record the calculation.
- [ ] Agree the Sprint 1 Goal and add only stories that fit the agreed velocity.
- [ ] Add tasks/sub-issues for at least one Sprint 1 story.
- [ ] Obtain team approval of the proposed DoR and DoD.
- [ ] Configure one-approval branch protection on `main`, or document the PR-only fallback in the DoD.
- [ ] Complete at least one issue → branch → PR → review → approval example.
- [ ] Create Git tag `d2` after final team review.

**Current boundary:** Repository documentation and the PR template are prepared. Project settings, team estimates, P1 capacity and Sprint 1 selection still require team action/confirmation.

## 12. References

- Official requirements: `6_flight_claims_requirements.pdf`, especially Sections 2–10.
- Assignment instructions: `README.pdf`, P2 acceptance criteria.
- P1 traceability: `docs/d1-plan/requirements-coverage.md`.
- P1 WBS: `docs/d1-plan/wbs.md`.
