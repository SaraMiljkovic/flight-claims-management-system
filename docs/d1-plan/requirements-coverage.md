# R1 Requirements-to-WBS and Product Backlog Coverage

**Project:** Flight Claims Management System  
**Deliverables:** P1 Project Planning (`d1`) / P2 Product Backlog Traceability  
**Status:** Finalized

---

## Summary

All **18 mandatory functional requirements (`Must` FRs)** of Release 1 are mapped to:
1. At least one concrete WBS leaf task in `docs/d1-plan/wbs.md` (with earlier task-description refinements for `FR-03`, `FR-10`, `FR-21`, `FR-22`, and `FR-60` now incorporated directly into the finalized WBS).
2. At least one User Story in the P2 Product Backlog (`docs/d2-backlog/README.md`).

All **12 R1 non-functional requirements (`NFR-06`–`NFR-16`, `NFR-18`)** are mapped to design/implementation tasks and explicit verification tasks in Phase 5 and Phase 6 (`NFR-01`–`NFR-05` and `NFR-17` apply to final delivery per Section 8 of the official specification).

The [final delivery criteria](specification-review.md#final-delivery-criteria) cover `NFR-01`–`NFR-05` and `NFR-17`. Across the system, log every HTTP request with a correlation ID and expose latency, error rate and queue size metrics.

This review confirms planning traceability coverage, not implementation or test completion.

---

## Mandatory Functional Requirements Coverage Matrix (18/18 Must FRs)

| Requirement | WBS Task(s) | Product Backlog Story | Coverage |
|---|---|---|---|
| FR-01 | 4.1.1, 4.1.5 | [US-11 #15](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/15) | WBS + Story |
| FR-02 | 4.1.2 | [US-10 #14](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/14) | WBS + Story |
| FR-03 | 4.1.3, 4.6.1 | [US-02 #6](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/6), [US-14 #18](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/18) | WBS + Story |
| FR-04 | 4.1.4, 4.1.5 | [US-10 #14](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/14) | WBS + Story |
| FR-10 | 4.2.1, 4.2.4 | [US-01 #5](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/5) | WBS + Story |
| FR-11 | 4.2.2 | [US-01 #5](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/5) | WBS + Story |
| FR-12 | 4.2.3 | [US-01 #5](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/5) | WBS + Story |
| FR-13 | 4.2.4, 4.2.5 | [US-02 #6](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/6), [US-13 #17](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/17) | WBS + Story |
| FR-20 | 4.3.1, 4.3.5 | [US-03 #7](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/7) | WBS + Story |
| FR-21 | 4.3.2 | [US-03 #7](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/7) | WBS + Story |
| FR-22 | 4.3.3, 4.3.5, 4.6.1–4.6.3 | [US-09 #13](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/13), [US-14 #18](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/18) | WBS + Story |
| FR-23 | 4.3.4, 4.3.5 | [US-09 #13](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/13) | WBS + Story |
| FR-24 | 4.4.1–4.4.4 | [US-12 #16](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/16) | WBS + Story |
| FR-31 | 4.5.1 | [US-04 #8](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/8) | WBS + Story |
| FR-32 | 4.5.2 | [US-03 #7](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/7), [US-12 #16](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/16), [US-13 #17](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/17) | WBS + Story |
| FR-33 | 4.5.3 | [US-04 #8](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/8) | WBS + Story |
| FR-60 | 4.7.1, 4.7.2 | [US-14 #18](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/18) | WBS + Story |
| FR-61 | 4.7.2, 4.7.3 | [US-14 #18](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/18) | WBS + Story |

---

## R1 Non-Functional Requirements Coverage (`NFR-06`–`NFR-16`, `NFR-18`)

Per Section 8 of the official specification, `NFR-06`–`NFR-16` and `NFR-18` are verified at R1 delivery, whereas `NFR-01`–`NFR-05` and `NFR-17` apply to final delivery:

| NFR ID | Requirement Focus (Specification §8) | Implementation / Setup Tasks | Verification Tasks |
|---|---|---|---|
| **NFR-06** | Non-blocking email delivery & retry handling up to 24h | `2.2.4`, `4.5.3` | `5.1.4` |
| **NFR-07** | HTTPS transport (`TLS 1.2+`) & secure password hashing (`bcrypt`/`argon2`) | `2.1.3`, `3.2.3`, `4.1.1` | `5.1.1`, `5.2.1` |
| **NFR-08** | No high-severity OWASP Top 10 vulnerabilities | `2.1.3`, `3.2.3`, `4.1.1`–`4.1.3`, `4.2.1` | `5.2.1` |
| **NFR-09** | Access isolation & protection of passenger requests and IBAN data | `2.1.3`, `4.1.3`, `4.6.1`, `4.7.2` | `5.1.1`, `5.2.1` |
| **NFR-10** | GDPR compliance, EU data storage & access audit logs | `3.2.2`, `4.7.1`, `4.7.2` | `5.1.1`, `5.2.1` |
| **NFR-11** | Staff usability after 2 hours of training (≤ 2 errors/hour) | `2.2.3`, `4.3.5`, `4.4.4`, `4.6.3`, `6.2.1`, `6.2.2` | `5.2.2` |
| **NFR-12** | Passenger claim submission in no more than 3 steps | `2.2.3`, `4.2.4` | `5.2.2` |
| **NFR-13** | WCAG 2.1 Level AA accessibility compliance | `2.2.3`, `4.1.5`, `4.2.4`, `4.3.5` | `5.2.2` |
| **NFR-14** | Support the latest two versions of each browser (Chrome, Firefox, Edge and Safari) and viewport widths ≥ 360px | `2.2.3`, `4.2.4`, `4.3.5` | `5.2.2` |
| **NFR-15** | Automated test coverage of ≥ 80% of new code | `3.2.1`, `5.1.1`–`5.1.4` | `5.2.3` |
| **NFR-16** | Containerization & one-command local startup | `3.1.3`, `6.1.1` | `5.2.3`, `6.1.2` |
| **NFR-18** | Automated CI pipeline (build, tests & security checks) | `3.2.1` | `5.2.3`, `6.1.2` |

---

## Critical Requirement: FR-24 / BR-06

* Approval amount `> EUR 400` requires a proposal (`4.4.1`).
* Confirmation must come from a different senior reviewer in the same team (`4.4.2`).
* A returned proposal requires a mandatory comment (`4.4.3`).
* The proposal and reviewer decisions must be recorded in the immutable audit history (`4.7.1`, `4.7.2`).
* Related Product Backlog item: [US-12 #16](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/16).

---

## Conclusion

All **18/18 `Must` functional requirements** and **12/12 R1 non-functional requirements** (`NFR-06`–`NFR-16`, `NFR-18`) are traced to finalized WBS tasks, verification deliverables, and Product Backlog user stories. This document confirms planning coverage only, not implementation or test execution.