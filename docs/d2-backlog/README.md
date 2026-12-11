# P2 — Product Backlog & Sprint 1

## 1. Purpose

This document describes the Product Backlog and the initial Sprint 1 planning for the Flight Claims Management System.

The backlog is based on the official requirements specification, especially Section 10 (Initial Product Backlog). Functional requirements (FR) and business rules (BR) remain traceable to the original specification. The specification itself is not modified.

The initial story-point estimates in the specification are indicative. The team must review and re-estimate them during backlog refinement.

## 2. Team roles

| Member | Team role | Main responsibility |
|---|---|---|
| Sara Miljkovic | Product Owner | Requirements, user stories, priorities, acceptance criteria and acceptance of completed work |
| Theofania | Scrum Master | Coordination, GitHub Project and sprint organization, dependencies and progress tracking |

These are the team's coursework roles. They are distinct from the hypothetical project resources and roles described in the project plan.

## 3. Initial Product Backlog

The following 14 stories reproduce the initial backlog from Section 10 of the official specification. The original points and release assignments are retained here as a baseline for team refinement.

| ID | User story (summary) | Requirements | Initial points | Release |
|---|---|---|---:|---|
| US-01 | Submit a compensation claim | FR-10, FR-11, FR-12 | 5 | R1 |
| US-02 | View the status of submitted claims | FR-13, FR-03 | 3 | R1 |
| US-03 | Claim handling from the shared queue and notification when the passenger replies | FR-20, FR-21, FR-32, BR-03, BR-04 | 5 | R1 |
| US-04 | Receive email notifications when claim status changes | FR-31, FR-33 | 2 | R1 |
| US-05 | Attach supporting documents | FR-14 | 3 | R2 |
| US-06 | Automatically escalate overdue claims | FR-40–FR-42, BR-10–BR-13 | 8 | R2 |
| US-07 | Management dashboard (EPIC) | FR-50 | 13 (epic) | R3 |
| US-08 | Retrieve flight information and suggest compensation amount | FR-17, FR-28, BR-07 | 5 | R2 |
| US-09 | Request information, evaluate claims, approve or reject, and communicate with the passenger | FR-22, FR-23, Section 5.2, BR-01, BR-02, BR-05 | 5 | R1 |
| US-10 | Manage users and teams | FR-02, FR-04 | 3 | R1 |
| US-11 | Sign in with email and password | FR-01, NFR-07 | 3 | R1 |
| US-12 | Obtain a second approval for proposed amounts above €400 | FR-24, FR-32, BR-06 | 8 | R1 |
| US-13 | Appeal a rejected claim | FR-13, FR-32, Section 5.2, BR-01 | 3 | R1 |
| US-14 | View approved claims and record payments | FR-03, FR-22, FR-60, FR-61 | 3 | R1 |

**Important:** The initial points are not yet the team's final estimates. The team will review priorities and estimates before finalizing the backlog and Sprint 1.

## 4. Detailed user story — US-01

### US-01: Submit a compensation claim

**User story**

As a passenger, I want to submit a compensation claim with my booking, flight and problem details, so that I can request compensation.

**Traceability:** FR-10, FR-11, FR-12  
**Initial estimate:** 5 story points  
**Release:** R1

#### Acceptance criteria

**AC-01 — Successful submission**

- **Given** an authenticated passenger has entered a six-character PNR, flight number, a flight date that is not in the future, claim type, problem description, beneficiary full name and IBAN,
- **When** the passenger submits the claim,
- **Then** the system creates the claim and records its submission date and time.

**AC-02 — Required-field and input validation**

- **Given** one or more required fields are missing or invalid,
- **When** the passenger attempts to submit the claim,
- **Then** the system prevents submission and identifies the information that must be corrected.

**AC-03 — Unique claim reference**

- **Given** a claim has been submitted successfully,
- **When** the system registers the new claim,
- **Then** it assigns a unique, readable claim reference and records the submission timestamp.

**AC-04 — Automatic routing**

- **Given** a new claim has been submitted,
- **When** the system processes the claim type,
- **Then** it routes the claim to the corresponding team queue:
  - Delay → Delays
  - Cancellation → Cancellations & Boarding
  - Denied boarding → Cancellations & Boarding
  - Baggage → Baggage

## 5. Decomposition of the dashboard epic — US-07

US-07 is identified as an epic in the official specification and must be decomposed into smaller, independently manageable stories.

The following are proposed child stories for refinement:

| Proposed ID | Proposed user story | Traceability |
|---|---|---|
| US-07.1 | As a manager, I want to view open claims by team and status, so that I can monitor workload. | FR-50 |
| US-07.2 | As a manager, I want to view average first-response and decision times, so that I can monitor service performance. | FR-50 |
| US-07.3 | As a manager, I want to view the percentage of decisions made within deadlines, so that I can monitor timeliness. | FR-50 |
| US-07.4 | As a manager, I want to view approval and appeal rates, so that I can monitor claim outcomes. | FR-50 |
| US-07.5 | As a manager, I want to view monthly amounts paid, so that I can monitor compensation expenditure. | FR-50 |

These child stories are proposals, not yet approved backlog items. They must be checked against INVEST and estimated by the team. The epic's original 13 points must not automatically be copied to every child story.

## 6. Backlog refinement and traceability

The following activities remain open:

- Write and review acceptance criteria for all stories that are candidates for Sprint 1 (at least two Given/When/Then criteria per Sprint 1 story).
- Create all 14 initial stories as GitHub Issues, including points, release and FR/BR traceability.
- Review the coverage matrix so that every Must functional requirement maps to a planning task and a backlog story.
- Refine the proposed US-07 epic decomposition and assess the child stories using INVEST.
- Re-estimate stories as a team and record the estimation approach.
- Prioritize the backlog; record the rationale for the top five stories or document a planning-poker round.
- Select Sprint 1 stories based on the team's capacity and calculate Sprint 1 velocity.
- Add tasks as sub-issues for at least one Sprint 1 story.

## 7. Sprint 1

**Sprint Goal:** To be agreed by the team after backlog refinement.

**Selected stories:** Pending team planning.

**Team capacity and velocity calculation:** Pending team planning.

The Sprint 1 scope must fit the calculated capacity. The initial points in Section 3 are reference estimates only and must not be treated as confirmed velocity.

## 8. Definition of Ready (DoR)

To be completed and agreed by the team. It should define the minimum information required before a story can enter a sprint, including a clear user story, traceability, acceptance criteria, dependencies and an estimate.

## 9. Definition of Done (DoD)

To be completed and agreed by the team. It must be written and connected to the applicable R1 non-functional requirements (NFRs). The coursework is a design deliverable: implementation tasks, automated tests and CI from example projects must not be represented as work actually completed by this team unless they are genuinely performed.

## 10. GitHub Project

**Project URL:** To be added.

The GitHub Project will contain the Product Backlog and Sprint 1. Each story will be represented by an issue with its estimate, release and FR/BR traceability. The project will also record the Sprint Goal, selected stories and supporting tasks.
