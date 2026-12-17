# ADR-0002: Asynchronous Outbox for Email Notifications

## Status
Accepted

## Context
The system must send email notifications to passengers (`FR-31`) and internal staff (`FR-32`) on key claim events without blocking or failing the user's primary action if email delivery fails (`FR-33`). When the existing corporate SMTP server (`IF-01`, `C-02`) is unavailable or rejects a message, the system must retry delivery for up to 24 hours (`NFR-06`) while maintaining `NFR-01` latency (`<300 ms` p95) and container deployment simplicity (`NFR-16`).

## Decision
We will persist email notification records in a **PostgreSQL outbox table** within the same database transaction as the triggering domain state change, and have the **Background Worker** poll pending outbox entries to send emails via `IF-01` (`C-02`) with retries for up to 24 hours (`NFR-06`), recording delivery outcomes without blocking user actions (`FR-33`).

## Consequences
- **Positive:** Outbox entries are never lost if a container restarts (`NFR-05`) or if the corporate SMTP server (`C-02`) is temporarily down (`NFR-06`). User-facing requests remain fast (`NFR-01`) and resilient (`FR-33`), and no separate message broker service is needed in R1 (`NFR-16`).
- **Negative:** Asynchronous polling introduces a short delivery delay (typically a few seconds), and the outbox table requires idempotent send tracking and periodic retention cleanup (`NFR-03`).

## Alternatives Considered
- **Synchronous SMTP delivery during HTTP requests:** Rejected because SMTP timeouts or outages would slow down or fail user operations (`FR-33`, `NFR-01`).
- **In-memory background queue:** Rejected because queued notifications would be lost on process or container restarts (`NFR-06`).
- **External message broker (such as RabbitMQ or Kafka) in R1:** Rejected because an additional broker adds infrastructure overhead that is unnecessary for R1 (`NFR-16`).
