# P6 — Claims REST API (design specification)

Team 88 · Flight Claims Management System  
Tracking issue: [#39](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/39)

**Status:** Ready for peer review; not yet approved or tagged. Based on Flight Claims Requirements v1.5 (§§2, 4–8, 11), merged P3 architecture and merged P4 BPMN. Acceptance criteria checked against the assignment README (21 December 2026), Helpdesk §11.2 and the Flight Claims-specific §11.

## 1. Scope and design boundary

Defines the REST/JSON API of the central Claim Management Service defined by [P3](../architecture/README.md), for use by the passenger/staff web application and authorized Background Worker. Authentication, role and object-level authorization, transactional claim changes, immutable audit records, and outbox notifications follow [ADRs 0001–0004](../adr/README.md). User-facing requests use HTTPS; worker operations use an authenticated, internal-only service identity. This is a specification, not a running implementation or a claim that tests have passed.

The R1 contract specifies the mandatory workflows. R2-only operations exercised by the [P4 design](../d4-bpmn/README.md) (senior assignment/reassignment, escalation and flight-data/compensation suggestions) must be labeled R2 and must not silently expand R1. The IF-02 external-system integration (FR-16) is distinct from this internal portal/staff API and not enabled in R1. The Director receives escalation notifications and does not perform claim state transitions.

## 2. Proposed API contract conventions

- Base path `/api/v1`; named operation IDs are stable references for P7.
- Role, active account, team and ownership are derived server-side; never accepted from client claims of identity. The contract uses bearer authentication for portal/staff and a separate worker identity.
- Explicit commands, not unrestricted status writes: the server validates current state, actor, inputs, and allowed transition atomically. Use 409 for illegal state changes or direct approval over EUR 400 and 403 for a proposer reviewing their own proposal. Other proposed conventions: 400 invalid input, 401 unauthenticated, 403 forbidden action, 404 absent or invisible resource, 409 conflicting concurrent action.
- Role-specific response views: the owning passenger and eligible Finance alone can receive IBAN. Finance sees APPROVED or paid CLOSED claims only; never attachments, messages or internal notes. Staff claim access is limited according to §2; admin does not read claims. All views omit unauthorized fields; audit entries never contain raw or masked IBAN.
- Use integer minor currency units (EUR cents) in request/response amounts; document EUR display equivalents. This is a design convention, not a change to FR-22 thresholds.
- Server-generated identifier, timestamps, state, assignment and recorded proposal/payment fields cannot be overridden by client input. State changes, audit records and outbox records must commit atomically. Worker sends email independently with retries up to 24 hours.
- 30-day timers are calendar days and checked at least hourly. R2 SLA clocks use business time (Europe/Athens, Monday–Friday 09:00–17:00, official Greek holidays excluded), pause in AWAITING_INFO, and continue in PENDING_APPROVAL.

## 3. Operation catalogue and P4 mapping

| Operation ID | Method and path (under /api/v1) | Actor / release | BPMN ID(s) | Requirements |
|---|---|---|---|---|
| registerPassenger | POST /auth/register | Public / R1 | Supporting capability | FR-04, NFR-07 |
| signIn | POST /auth/login | Public / R1 | Supporting capability | FR-01, NFR-07 |
| createStaff | POST /staff | Admin / R1 | Supporting capability | FR-02, FR-04 |
| updateStaff | PATCH /staff/{userId} | Admin / R1 | Supporting capability | FR-02, FR-04 |
| submitClaim | POST /claims | Passenger / R1 | submit, register | FR-10–12, FR-31 |
| listClaims | GET /claims | Authorized §2 roles / R1 | Supporting capability | FR-03, FR-13 |
| getClaim | GET /claims/{claimId} | Authorized §2 roles / R1 | Supporting capability | FR-03, FR-13 |
| listTeamQueue | GET /teams/{teamId}/queue | Handler/senior, own team / R1 | assignChoice | FR-20 |
| takeClaim | POST /claims/{claimId}/take | Handler, own team / R1 | take, recordOwner | FR-21, BR-03/04 |
| assignClaim | POST /claims/{claimId}/assign | Senior, own team / R2 | assign, recordOwner, seniorOther | FR-26, BR-03/04/12 |
| requestInformation | POST /claims/{claimId}/request-information | Assigned owner / R1 | ask | FR-22/23/31 |
| postMessage | POST /claims/{claimId}/messages | Passenger or authorized team staff / R1 | reply, resume, message, withdrawRecord | FR-23/31/32, §5.2 |
| listMessages | GET /claims/{claimId}/messages | Passenger or authorized team staff / R1 | Supporting capability | FR-03, FR-23 |
| approveClaim | POST /claims/{claimId}/approve | Assigned owner / R1 | amount, threshold, approve | FR-22, BR-06 |
| createApprovalProposal | POST /claims/{claimId}/proposals | Assigned owner / R1 | threshold, propose | FR-24/32, BR-06 |
| decideApprovalProposal | POST /claims/{claimId}/proposals/{proposalId}/decision | Independent active same-team senior / R1 | confirm, confirmChoice, return, approve | FR-24/32, BR-06 |
| rejectClaim | POST /claims/{claimId}/reject | Assigned owner / R1 | reject | FR-22/31, §5.2 |
| listRejectionReasons | GET /rejection-reasons | Handler/senior / R1 | Supporting capability | FR-22 |
| appealClaim | POST /claims/{claimId}/appeals | Owning passenger / R1 | appeal, appealAssign | FR-13/32, §5.2 |
| correctClaimType | PATCH /claims/{claimId}/type | Authorized owner/senior / R1; cross-team reassignment during review R2 | preType, preRoute, typeChange, seniorOther | BR-05, FR-12/26 |
| correctIban | PATCH /claims/{claimId}/iban | Owning passenger / R1 | Supporting action, guard §5.2 | FR-03/60, NFR-09 |
| registerPayment | POST /claims/{claimId}/payments | Finance / R1 | pay, close | FR-22, BR-01/02 |
| getClaimHistory | GET /claims/{claimId}/history | Authorized staff / R1 | Supporting capability | FR-60/61, NFR-10 |
| runLifecycleJobs | POST /internal/jobs/lifecycle | Background Worker / R1 | hourlyInfo, resume, hourlyClose, autoClose | §5.2, FR-60 |
| runDeadlineJobs | POST /internal/jobs/deadlines | Background Worker / R2 | monitor, tick, check, warn, first, dec, directorFirst, directorDec | FR-40–42, BR-10–13 |
| reviseDecisionDeadline | POST /claims/{claimId}/decision-deadline | Same-team senior / R2 | seniorOther, seniorDone | FR-23/40/42, BR-12 |
| suggestCompensation | GET /claims/{claimId}/compensation-suggestion | Authorized team staff / R2 | amount | FR-17/28, BR-07 |

Operation paths and naming are design decisions; OpenAPI is the normative contract for P7.

## 4. Files and completion gate

- [x] [`openapi.yaml`](openapi.yaml) — OpenAPI 3.0.3 contract, 27 operations, 25 paths, 34 component schemas; 17 request-body media sections and 144 response media sections, each with examples (18 individual request examples and 148 individual response examples).
- [x] [`class-diagram.puml`](class-diagram.puml) — domain types, relationships, multiplicities and security/audit boundaries.
- [x] [`sequence-submit.puml`](sequence-submit.puml) — submit claim with outbox email (FR-10–12/31/33).
- [x] [`sequence-four-eyes.puml`](sequence-four-eyes.puml) — proposal and independent confirmation/return (FR-24, BR-06).
- [x] Generated and visually inspected all three SVG exports: [class diagram](class-diagram.svg), [submission and email](sequence-submit.svg), [four-eyes approval](sequence-four-eyes.svg). Re-rendered committed sources successfully with PlantUML.
- [x] [Acceptance and traceability review](acceptance-review.md): all §5.2 transitions, P4 paths and Must requirements mapped to operations.
- [ ] Independent P7 follow-up (#40): its owner checks written tests against the reviewed P6 contract. This is not a prerequisite to opening the P6 PR; no P7 deliverable is included here.
- [ ] Peer review via PR referencing #39; only after acceptance create tag `d6`.

## 5. Contract validation

Version 0.2.0 passed structural validation against the OpenAPI 3.0 schema (zero errors) and local checks for unresolved references, unique operation IDs, required path parameters, security scheme references and JSON Schema compatibility of every single and named example (zero issues). The validator also tolerates absent operation-level security, bodyless responses and non-JSON responses; regression checks verified these cases and confirmed that invalid JSON examples still fail. These checks do not execute HTTP requests. Reproduce the checks with the commands below.

```sh
python3 -m pip install openapi-spec-validator PyYAML jsonschema
openapi-spec-validator openapi.yaml
python3 validate_contract.py openapi.yaml
```

## 6. Diagram export

The editable PlantUML sources are included. From this directory, with Java and PlantUML available, run:

```sh
plantuml -tsvg class-diagram.puml sequence-submit.puml sequence-four-eyes.puml
```

Alternatively, substitute `java -jar /path/to/plantuml.jar` for `plantuml`. The class diagram uses the default Graphviz layout with polyline edges. The exports below were generated with PlantUML, and the sources were re-rendered and visually inspected. Use SVG zoom for the dense class relationships.

### Class diagram

![Claim Management Service design class diagram](class-diagram.svg)

### Sequence — claim submission and asynchronous email

![Claim submission and asynchronous email](sequence-submit.svg)

### Sequence — independent approval above EUR 400

![Independent second approval above EUR 400](sequence-four-eyes.svg)

No bonus implementation is included.
