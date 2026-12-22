# P6 — Acceptance and traceability review

Team 88 | Requirements v1.5 §11, Helpdesk §11.2, assignment README (21 December 2026). Design-only, version 0.2.0.

## Acceptance checks

| Criterion | Evidence |
|---|---|
| OAS3 contract with examples and errors | openapi.yaml, 27 operations, 25 paths, 34 component schemas; every request and response media section has an example. Structure and examples checked locally. |
| Submission, listing, detail, status actions, assignment and messaging | Operation catalogue in README; explicit status commands enforce server-side guards. |
| Separate approval proposal and independent confirmation/return | createApprovalProposal, decideApprovalProposal; pending proposal discoverable from authorized staff detail, senior review inbox via listClaims. |
| 409 for forbidden transition or valid direct amount above EUR 400 | approveClaim, takeClaim, requestInformation, appealClaim, registerPayment and other mutation commands; explicit transition guards. |
| 403 for proposer confirming own proposal | decideApprovalProposal, SELF_REVIEW_FORBIDDEN; same-team active independent senior also required for return. |
| UML class diagram and at least two sequences | Three editable .puml sources and matching SVG exports; re-rendered committed sources and visually inspected all three. |
| P4 state-changing tasks correspond to operations | Matrix below. |
| Implementation optional | No running system or deployed API is claimed. |

## Lifecycle and P4 mapping

| §5.2 transition or action | P4 IDs | API operation (success) |
|---|---|---|
| Initial submission → SUBMITTED | submit, register | submitClaim (201) |
| SUBMITTED → IN_REVIEW | take, assign, recordOwner | takeClaim (200); assignClaim (200, R2) |
| IN_REVIEW → AWAITING_INFO | ask | requestInformation (200) |
| AWAITING_INFO → IN_REVIEW | reply, hourlyInfo, resume | postMessage (201); runLifecycleJobs (200) |
| IN_REVIEW → APPROVED ≤400 EUR | amount, threshold, approve | approveClaim (200) |
| IN_REVIEW → PENDING_APPROVAL >400 EUR | threshold, propose | createApprovalProposal (201) |
| PENDING_APPROVAL → APPROVED | confirm, confirmChoice, approve | decideApprovalProposal (200) |
| PENDING_APPROVAL → IN_REVIEW | confirm, confirmChoice, return | decideApprovalProposal (200) |
| IN_REVIEW → REJECTED | decision, reject | rejectClaim (200) |
| REJECTED → IN_REVIEW | appeal, appealAssign | appealClaim (201) |
| REJECTED → CLOSED | hourlyClose, autoClose | runLifecycleJobs (200) |
| APPROVED → CLOSED | pay, close | registerPayment (201) |
| Same-state correction and withdrawal | preType, preRoute, typeChange, message, withdrawRecord | correctClaimType (200), postMessage (201); withdrawal requires prior take/return as applicable then reject and close |
| R2 escalation and senior action | monitor, tick, warn, first, dec, seniorOther, directorFirst, directorDec | runDeadlineJobs (200), assignClaim (200), correctClaimType (200), reviseDecisionDeadline (200), decideApprovalProposal (200); Director notification only |

## Must functional requirement coverage

| FR | Operation or supporting design |
|---|---|
| FR-01 | signIn |
| FR-02 | Per-operation RBAC, same-team/owner checks; createStaff/updateStaff |
| FR-03 | listClaims, getClaim, getClaimHistory; field-scoped Finance/Passenger/Staff views |
| FR-04 | registerPassenger, createStaff, updateStaff; at least two active seniors per team |
| FR-10 | submitClaim |
| FR-11 | submitClaim; server ID and timestamp |
| FR-12 | submitClaim, correctClaimType |
| FR-13 | listClaims, getClaim, appealClaim |
| FR-20 | listTeamQueue |
| FR-21 | takeClaim |
| FR-22 | requestInformation, approveClaim, createApprovalProposal, decideApprovalProposal, rejectClaim, registerPayment |
| FR-23 | requestInformation, postMessage, listMessages |
| FR-24 | createApprovalProposal, decideApprovalProposal |
| FR-31 | submission/state-change/staff-message notification via transactional outbox |
| FR-32 | take, assignment, reply, proposal, decision, appeal notifications via outbox |
| FR-33 | worker retries asynchronous SMTP delivery, never blocks accepted actions |
| FR-60 | append-only change events; correctIban event contains no IBAN value |
| FR-61 | getClaimHistory, read-only authorized history |

## Consistency decisions and limits

- P3 ADR-0001: REST/JSON HTTPS, modular monolith, worker service identity.
- ADR-0002: atomic claim + audit + outbox transaction; email retry up to 24h (NFR-06).
- ADR-0003: atomic state/amount checks and database-level independent approver guard (BR-06).
- ADR-0004: encrypted IBAN, role-specific field projection; successful staff access logged. Finance detail schema accepts only APPROVED or paid CLOSED and requires payment data for the latter.
- Release labels distinguish R1 from selected P4 R2 operations. General search, attachments, flight-data ingestion/update UI, internal notes, R2 configuration and R3 reports/payment-file export remain outside this P6 workflow contract. IF-02 is a distinct R2 integration (no IBAN exposure), not the portal API.
- HTTP semantics and integer cents are design decisions. Actual rejection catalog contents are to be configured rather than invented. The contract does not prove runtime authorization or performance. P7 is independently owned and should use these operation IDs/status codes after review.
