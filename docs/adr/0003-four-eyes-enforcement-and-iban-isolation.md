# ADR-0003: Domain-Level Four-Eyes Enforcement and IBAN Isolation

## Status
Accepted

## Context
Proposed compensation approvals exceeding 400 EUR require a proposal by one senior assessor and confirmation by a different senior assessor on the same team (`FR-24`, `BR-06`). In addition, role permissions and beneficiary IBAN visibility must be strictly enforced across the application (`FR-02`, `FR-03`, `NFR-09`): `Finance Officer` users may view only `APPROVED` or paid `CLOSED` claims together with the IBAN to record payment (`FR-22`), without access to attachments (`IF-04`), messages (`FR-23`), or internal notes (`FR-03`, `NFR-09`). All claim changes and staff access must be recorded in an immutable audit log (`FR-60`, `FR-61`, `NFR-10`) without exposing raw IBAN values, within EU hosting (`C-01`, `NFR-10`).

## Decision
We will enforce the four-eyes rule (`BR-06`) in the **Claim Management Service** workflow logic—verifying that `confirmed_by_id != proposed_by_id` and both belong to the claim's team—backed by a **PostgreSQL check/uniqueness constraint**. We will encrypt beneficiary IBANs at rest in PostgreSQL (`C-01`, `NFR-07`, `NFR-10`), restrict IBAN disclosure strictly to the owning passenger and authorized `Finance Officer` workflow (`FR-03`, `FR-22`, `NFR-09`), and record immutable `ClaimEvent` audit entries (`FR-60`, `FR-61`) plus staff access logs (`NFR-10`) that capture actor, timestamp, claim type/amount changes, and masked IBAN references without ever exposing raw IBAN values.

## Consequences
- **Positive:** Four-eyes (`BR-06`) and IBAN/role isolation (`FR-03`, `NFR-09`) cannot be bypassed by UI hiding or direct API calls, and every transition, edit, or staff access is auditable (`FR-60`, `FR-61`, `NFR-10`) with EU data residency (`C-01`).
- **Negative:** Requires role-specific read/write DTOs, key management for IBAN encryption (`NFR-07`), and thorough authorization and four-eyes test coverage (`NFR-15`).

## Alternatives Considered
- **Frontend-only UI restrictions:** Rejected because a client or direct API call could still attempt self-approval (`BR-06`) or query unauthorized IBAN fields (`NFR-09`).
- **Separate payment service in R1:** Rejected because keeping payment closure (`FR-22`) and `ClaimEvent` auditing (`FR-60`) inside the modular monolith preserves atomic consistency within the 40-day R1 timeline (`§1.5`).
