# Software Architecture Diagrams

This document describes the R1 software architecture of the **Flight Claims Management System** (`6_flight_claims_requirements.pdf` v1.5) across C4 (Context, Containers, Components) and UML (Component, Deployment) views. All architecture decisions are recorded in [ADR-0001](../adr/0001-modular-monolith-architecture.md) through [ADR-0003](../adr/0003-four-eyes-enforcement-and-iban-isolation.md) (catalog in [docs/adr/README.md](../adr/README.md)).

## Architecture Views

### 1. C4 System Context Diagram (`c4-context.puml`)
![C4 System Context Diagram](img/c4-context.png)

Shows all six Section 2 user roles (`Passenger`, `Claims Handler`, `Senior Assessor`, `Finance Officer`, `Customer Service Director`, `System Administrator`) while excluding non-user stakeholders (`Data Protection Officer`, `Development & Operations Team`), clarifies `Finance Officer` access restrictions (`FR-03`, `NFR-09` — viewing only `APPROVED` or paid `CLOSED` claims with IBAN, without attachments, messages, or internal notes), and includes all Section 7.2 interfaces (`IF-01`..`IF-05`) with `[R2]` and `[R3]` scope markers.

### 2. C4 Containers Diagram (`c4-containers.puml`)
![C4 Containers Diagram](img/c4-containers.png)

Shows the four runtime containers (`Web Application`, `Claim Management Service`, `Background Worker`, and `PostgreSQL Database`) justified by `ADR-0001` through `ADR-0003` and constraints `C-02`/`C-03`, with every relationship labeled with its protocol (`HTTPS (TLS 1.2+)`, `REST / JSON over HTTPS`, `SQL / TLS`, `SMTP / STARTTLS`, `OIDC / HTTPS`), including `Background Worker` invoking hourly 30-day transition jobs (`§5.2`) via the `Claim Management Service` (`REST / JSON over HTTPS (Internal)`).

### 3. C4 Components Diagram — Claim Management Service (`c4-components.puml`)
![C4 Components Diagram](img/c4-components.png)

Details the internal modules of the central `Claim Management Service` (`Identity & RBAC`, `Claim Intake & Routing`, `Review & Lifecycle Workflow`, `Messaging`, `Payment & IBAN Isolation`, `Audit Trail & Access Log`, `Notification Outbox Publisher`, and `[R2]` `R2 Adapters`), covering claim type and amount changes, `FR-60` audit fields (actor, timestamp, before/after values, masked IBAN without exposing raw IBAN values), and staff access logging (`NFR-10`).

### 4. UML Component Diagram — Black-Box Interfaces (`uml-component.puml`)
![UML Component Diagram](img/uml-component.png)

Presents a black-box UML component view with named provided and required interfaces attached directly to components without ports, consistently showing `Background Worker` requiring `IScheduler` (`§5.2` 30-day timeouts) alongside `IOutbox` and `IMailRelay`.

### 5. UML Deployment Diagram — Production Environment (`uml-deployment.puml`)
![UML Deployment Diagram](img/uml-deployment.png)

Shows the production deployment in an EU cloud region (`C-01`, GDPR data residency `NFR-10`), `HTTPS (TLS 1.2+)` (`NFR-07`), containerized services (`NFR-16`) with replicas, `99.5%` availability (`NFR-04`), zero-downtime deployment (`NFR-05`), `<300ms` p95 latency (`NFR-01`), internal scheduled transition calls (`§5.2`) from `Background Worker` to `Claim Management Service`, and PostgreSQL primary/standby (`C-03`, `NFR-03`).

## Step 7 Quality Checklist

- Three Nygard ADRs (`0001`–`0003`) in `docs/adr/` with catalog in `docs/adr/README.md`, properly formatted Markdown headings/tables, requirement codes, and positive/negative consequences.
- Every C4 container justified by an ADR or requirement; all Section 2 user roles and Section 7.2 interfaces represented, and `Background Worker` communication aligned across diagrams.
- Every arrow labeled (with protocols on Containers and Deployment), non-R1 items marked (`[R2]`/`[R3]`), and PNG images stored in `docs/architecture/img/`.
