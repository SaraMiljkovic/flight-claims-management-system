\# Software Architecture Diagrams



This document describes the R1 software architecture of the \*\*Flight Claims Management System\*\* (`6\_flight\_claims\_requirements.pdf` v1.5) across C4 (Context, Containers, Components) and UML (Component, Deployment) views. All architecture decisions are recorded in \[ADR-0001](../adr/0001-modular-monolith-architecture.md) through \[ADR-0003](../adr/0003-four-eyes-enforcement-and-iban-isolation.md) (catalog in \[docs/adr/README.md](../adr/README.md)).



\## Architecture Views



\### 1. C4 System Context Diagram (`c4-context.puml`)

!\[C4 System Context Diagram](img/c4-context.png)



Shows all six Section 2 user roles (`Passenger`, `Claims Handler`, `Senior Assessor`, `Finance Officer`, `Customer Service Director`, `System Administrator`) while excluding non-user stakeholders (`Data Protection Officer`, `Development \& Operations Team`), and includes all Section 7.2 interfaces (`IF-01`..`IF-05`), explicitly marking `\[R2]` and `\[R3]` scope outside the R1 Must baseline.



\### 2. C4 Containers Diagram (`c4-containers.puml`)

!\[C4 Containers Diagram](img/c4-containers.png)



Shows the four runtime containers (`Web Application`, `Claim Management Service`, `Background Worker`, and `PostgreSQL Database`) justified by `ADR-0001` through `ADR-0003` and constraints `C-02`/`C-03`, with every relationship labeled and stating its protocol (`HTTPS TLS 1.2+`, `HTTPS REST / JSON`, `SQL / TLS`, `SMTP / STARTTLS`, `OIDC / HTTPS`), and marking `\[R2]`/`\[R3]` integrations.



\### 3. C4 Components Diagram — Claim Management Service (`c4-components.puml`)

!\[C4 Components Diagram](img/c4-components.png)



Details the internal modules of the central `Claim Management Service` (`Identity \& RBAC`, `Claim Intake \& Routing`, `Review \& Lifecycle Workflow`, `Messaging`, `Payment \& IBAN Isolation`, `Audit Trail`, `Notification Outbox`, and `\[R2]` `R2 Adapters`), with every component mapped to `FR`/`BR`/`NFR` codes or architectural decisions.



\### 4. UML Component Diagram — Black-Box Interfaces (`uml-component.puml`)

!\[UML Component Diagram](img/uml-component.png)



Presents a black-box UML component view with named provided and required interfaces attached directly to components without ports, covering the central service, supporting containers, and external interfaces (`IF-01`, `IF-02` `\[R2]`, `IF-04` `\[R2]`, `IF-05` `\[R2]`).



\### 5. UML Deployment Diagram — Production Environment (`uml-deployment.puml`)

!\[UML Deployment Diagram](img/uml-deployment.png)



Shows the production deployment in an EU cloud region (`C-01`, GDPR data residency `NFR-10`), `HTTPS (TLS 1.2+)` (`NFR-07`), containerized services (`NFR-16`) with replicas for availability and zero-downtime deployment (`NFR-04`, `NFR-05`, `<300ms` latency `NFR-01`), and PostgreSQL primary/standby (`C-03`, `NFR-03`).



\## Step 7 Quality Checklist



\- Three Nygard ADRs (`0001`–`0003`) in `docs/adr/` with catalog in `docs/adr/README.md`, requirement codes, and positive/negative consequences.

\- Every C4 container justified by an ADR or requirement; all Section 2 user roles and Section 7.2 interfaces represented.

\- Every arrow labeled (with protocols on Containers), non-R1 items marked (`\[R2]`/`\[R3]`), and PNG images stored in `docs/architecture/img/`.

