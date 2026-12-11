# P2 — Product Backlog & Sprint 1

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

The separate P1 coverage matrix at `docs/d1-plan/requirements-coverage.md` should be updated with this Story column only after the team confirms the mapping.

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
- It has a clear user story and business value.
- Its FR/BR/NFR traceability is recorded.
- Acceptance criteria are specific, testable and written in Given/When/Then.
- Relevant business-rule rejection cases are covered.
- Dependencies, role permissions and data constraints are identified.
- The story is sufficiently small and independently understandable.
- The team has reviewed and estimated it.
- The Product Owner has clarified open questions.

**Status:** Proposed checklist; to be agreed by the team.

## 9. Proposed Definition of Done (DoD)

A story is Done when:
- All agreed acceptance criteria are satisfied and reviewed by the Product Owner.
- The story's FR/BR traceability is retained.
- Applicable R1 NFR constraints are considered, including authorization/data isolation (NFR-09), privacy/audit (NFR-10), accessibility (NFR-13), and relevant security/usability requirements.
- Required documentation and diagrams are updated.
- The change is submitted through a Pull Request referencing its issue (for example, `Refs #N`).
- At least one other team member reviews and approves the Pull Request before merge.
- The Product Owner accepts the story and closes the issue.

**Status:** Proposed checklist; to be agreed by the team. This coursework is primarily a design deliverable: do not claim implementation, automated tests or CI execution unless actually performed.

## 10. GitHub Project setup — remaining configuration

The assignment README requires one private GitHub Project linked to the repository, with access for all team members and the instructor.

Required configuration:
- Fields: Points, Release and Sprint (two-week iteration).
- Status values: Backlog, Ready, In Progress, Review, Acceptance, Done.
- Workflow: Item added → Backlog.
- Workflow: Item closed → Done.
- Disable the Pull request merged workflow.
- Invite the other team member with Write access and the instructor with at least Read access.
- Keep the project Private.
- Add the 14 initial stories and the five dashboard child stories.
- Configure the US-07 parent/child relationship if supported.
- Create Sprint 1 and add a Sprint Goal, stories that fit velocity and sub-issues/tasks for at least one story.
- Ensure branch protection on main requires one approval; if unavailable, document the PR-only rule in DoD.
- Add a PR template with `Refs #`.
- Complete at least one issue → branch → PR → review → approval workflow.
- Create Git tag `d2` after the deliverable is complete.

**Project URL:** Pending creation and access configuration.

## 11. Remaining P2 checklist

- [x] Record all 14 initial specification stories.
- [x] Create 14 GitHub Issues with FR/BR references, original points and release.
- [x] Add Given/When/Then acceptance criteria to all 14 issues.
- [x] Create five proposed child issues for the US-07 dashboard epic.
- [x] Map all 18 Must FRs to at least one User Story.
- [ ] Review stories and acceptance criteria with the second team member.
- [ ] Confirm parent/child links for US-07 in the project.
- [ ] Complete team estimation / Planning Poker or top-five prioritization rationale.
- [ ] Review P1 Gantt/WBS and allocate the four R1 iterations.
- [ ] Calculate Sprint 1 velocity from actual team capacity.
- [ ] Create Sprint 1 with Sprint Goal and capacity-fitting stories.
- [ ] Add sub-issues/tasks for at least one Sprint 1 story.
- [ ] Finalize DoR and DoD with the team.
- [ ] Create and configure the private GitHub Project, access and workflows.
- [ ] Add Project URL to this document.
- [ ] Complete the required issue → branch → PR → review → approval example.
- [ ] Update the P1 coverage matrix with the Story column.
- [ ] Create Git tag `d2` after final review.

## 12. References

- Official requirements: `6_flight_claims_requirements.pdf`, especially Sections 2–10.
- Assignment instructions: `README.pdf`, P2 acceptance criteria.
- P1 traceability: `docs/d1-plan/requirements-coverage.md`.
- P1 WBS: `docs/d1-plan/wbs.md`.
