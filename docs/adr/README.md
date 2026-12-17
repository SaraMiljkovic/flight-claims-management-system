# Architecture Decision Records (ADRs)

Key architectural decisions for the Flight Claims Management System (R1 baseline, v1.5) in Nygard format.

| ADR | Decision | Requirements | File |
|-----|----------|--------------|------|
| ADR-0001 | Modular Monolith with Web App, Claim Service, Background Worker, and PostgreSQL | FR-01..FR-61, NFR-01, NFR-03, NFR-16, C-03 | [0001-modular-monolith-architecture.md](0001-modular-monolith-architecture.md) |
| ADR-0002 | Asynchronous Outbox with 24h retries for email notifications | FR-31..FR-33, NFR-06, IF-01, C-02 | [0002-asynchronous-outbox-email-notifications.md](0002-asynchronous-outbox-email-notifications.md) |
| ADR-0003 | Domain & DB four-eyes enforcement for claims above 400 EUR | FR-24, FR-60..61, BR-06, NFR-15 | [0003-four-eyes-enforcement.md](0003-four-eyes-enforcement.md) |
| ADR-0004 | Role-scoped IBAN encryption, Finance isolation, and raw-IBAN-free auditing | FR-03, FR-22, FR-60..61, NFR-07, NFR-09..10, C-01 | [0004-iban-protection-and-isolation.md](0004-iban-protection-and-isolation.md) |
