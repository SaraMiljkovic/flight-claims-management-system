# ADR-0003: Domain-Level Four-Eyes Enforcement

## Status
Accepted

## Context
Proposed compensation approvals exceeding 400 EUR require independent second approval before the claim can move to `APPROVED` (`FR-24`, `BR-06`). The assigned owner proposing the amount—whether a `Claims Handler` or a `Senior Assessor`—must not confirm their own proposal; an independent `Senior Assessor` on the same team must confirm or return it (`FR-04`, `FR-24`, `BR-06`). All proposal, return, and confirmation actions must be recorded in the immutable audit log (`FR-60`, `FR-61`).

## Decision
We will enforce the four-eyes rule (`BR-06`) in the **Claim Management Service** workflow and authorization layer—verifying that `confirmed_by_id != proposed_by_id`, that the confirmer holds the `Senior Assessor` role on the claim's team, and that any return includes a mandatory comment—backed by a **PostgreSQL check/uniqueness constraint** on approval confirmations.

## Consequences
- **Positive:** Four-eyes separation (`BR-06`) holds regardless of whether a `Claims Handler` or `Senior Assessor` initiates the proposal, and cannot be bypassed by UI hiding or direct API calls.
- **Negative:** Requires explicit proposer tracking on pending approvals, team-membership validation in tests (`NFR-15`), and at least two active `Senior Assessor` accounts per team (`FR-04`).

## Alternatives Considered
- **Frontend-only UI restrictions:** Rejected because a client or direct API call could still attempt self-confirmation (`BR-06`).
- **Restricting proposals > 400 EUR exclusively to `Senior Assessor` owners:** Rejected because `Claims Handler` owners can propose amounts > 400 EUR under `FR-24`/`BR-06`, provided an independent same-team `Senior Assessor` confirms.
