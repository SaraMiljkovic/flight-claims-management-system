# ADR-0001: Modular Monolith Architecture

## Status
Accepted

## Context
The Flight Claims Management System (Release R1 baseline, `6_flight_claims_requirements.pdf` v1.5) must support an estimated 30,000 claims per year (up to 60,000/year peak with 5-year retention under `NFR-03`), up to 300 concurrent users with p95 response latency under 300 ms (`NFR-01`), availability of 99.5% (`NFR-04`), zero-downtime upgrades (`NFR-05`), a 7-state claim lifecycle with hourly 30-day timeout transitions (`§5.1`–`§5.2`), team-routed queues (`FR-12`, `FR-20`), four-eyes approval above 400 EUR (`FR-24`, `BR-06`), and immutable audit logging (`FR-60`, `FR-61`) within an 8-week (40-day) R1 schedule (`§1.5`). Constraint `C-03` mandates PostgreSQL as the relational database management system, and `NFR-16` requires containerized deployment.

## Decision
We will structure the R1 system as a **Modular Monolith** deployed as containers (`NFR-16`): a **Web Application**, a **Claim Management Service** (containing logically separated internal modules with explicit interfaces), and a **Background Worker** (invoking internal scheduled operations on the Claim Management Service and processing email retries), all backed by a single **PostgreSQL** database (`C-03`).

## Consequences
- **Positive:** Single-database ACID transactions keep claim state transitions, four-eyes proposals, `FR-60` audit records (including claim type/amount changes and staff access logs under `NFR-10`), and notification outbox entries strictly consistent. In-process module calls avoid network serialization overhead to help satisfy `NFR-01` (`<300 ms` p95), and a small container footprint fits the 40-day R1 delivery schedule (`§1.5`).
- **Negative:** All backend modules share a single process fault domain and scale together rather than independently (`NFR-03`), requiring disciplined module boundaries, code reviews, and automated tests (`NFR-15`, `NFR-18`) to prevent unintended coupling.

## Alternatives Considered
- **Microservices architecture:** Rejected for R1 because distributed transactions across workflow, audit, and payment state add operational complexity that risks the 40-day R1 plan (`§1.5`).
- **Single-process monolith without a Background Worker:** Rejected because running hourly 30-day timeout checks (`§5.2`) and 24-hour SMTP retry loops (`NFR-06`) inside user request threads could degrade `NFR-01` latency and complicate `NFR-05` zero-downtime updates.
