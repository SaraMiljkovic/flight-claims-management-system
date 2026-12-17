# ADR-0004: Role-Scoped IBAN Protection and Audit Isolation

## Status
Accepted

## Context
Role permissions and beneficiary IBAN visibility must be strictly enforced across the application (`FR-02`, `FR-03`, `NFR-09`). `Finance Officer` users may view only `APPROVED` or paid `CLOSED` claims together with the IBAN to record payment (`FR-22`), without access to attachments (`IF-04`), messages (`FR-23`), or internal notes (`FR-03`, `NFR-09`). All claim changes—including IBAN updates—and staff access must be recorded in an immutable audit log (`FR-60`, `FR-61`, `NFR-10`) without ever storing raw IBAN values in logs, within EU hosting (`C-01`, `NFR-10`).

## Decision
We will encrypt beneficiary IBANs at rest in PostgreSQL (`C-01`, `NFR-07`, `NFR-10`), restrict IBAN disclosure strictly to the owning passenger and authorized `Finance Officer` payment views (`FR-03`, `FR-22`, `NFR-09`), and write immutable `ClaimEvent` audit entries (`FR-60`, `FR-61`) plus staff access logs (`NFR-10`) recording actor, timestamp, claim type/amount changes, and IBAN-change events/masked references **without ever recording raw IBAN values**.

## Consequences
- **Positive:** Prevents unauthorized IBAN exposure (`NFR-09`) and guarantees that audit/access logs remain compliant (`FR-60`, `NFR-10`) with EU data residency (`C-01`).
- **Negative:** Requires role-specific read/write DTOs, encryption key management (`NFR-07`), and dedicated authorization/redaction tests (`NFR-15`).

## Alternatives Considered
- **Logging masked or raw IBAN strings in audit payloads:** Rejected to eliminate any risk of leaking beneficiary IBAN values in log exports or backups (`FR-60`, `NFR-10`).
- **Separate payment service in R1:** Rejected because keeping payment closure (`FR-22`) and `ClaimEvent` auditing (`FR-60`) inside the modular monolith preserves atomic consistency within the 40-day R1 timeline (§1.5).
