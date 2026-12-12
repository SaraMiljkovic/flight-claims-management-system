# R1 Requirements-to-WBS Coverage Review

**Project:** Flight Claims Management System
**Deliverable:** P1
**Status:** Finalized

## Summary

All 18 mandatory functional requirements have at least one
corresponding task in the proposed WBS.

Initial assessment:

* 13 requirements adequately mapped.
* 5 requirements require more precise task descriptions.
* No Must requirement is completely unmapped.

## Required WBS Refinements

|Requirement|WBS Task|Required Action|
|-|-|-|
|FR-03|4.1.3|Specify all claim visibility and IBAN restrictions|
|FR-10|4.2.1|Include complete input validation|
|FR-21|4.3.2|Specify concurrency-safe claim acquisition|
|FR-22|4.3.3, 4.6.2|Include amount limits, rejection rules and payment details|
|FR-60|4.7.1|Specify all mandatory audit events|

## Critical Requirements

FR-24 / BR-06:

* Approval amount > EUR 400 requires a proposal.
* Confirmation must come from a different senior
reviewer in the same team.
* A returned proposal requires a comment.
* The proposal and reviewer decisions must be audited.

## 

\## R1 Non-Functional Requirements Coverage (`NFR-06`–`NFR-16`, `NFR-18`)



Every applicable R1 non-functional requirement is mapped to both implementation/setup tasks and explicit verification tasks in Phase 5 and Phase 6:



| NFR ID | Requirement Focus | Implementation / Setup Tasks | Verification Tasks |

|---|---|---|---|

| \*\*NFR-06\*\* | Non-blocking email delivery \& 24h retry policy | `2.2.4`, `4.5.3` | `5.1.4` |

| \*\*NFR-07\*\* | Password security \& session protection | `2.1.3`, `4.1.1` | `5.1.1`, `5.2.1` |

| \*\*NFR-08\*\* | HTTPS encryption \& secrets management | `3.2.3` | `5.2.1` |

| \*\*NFR-09\*\* | Data isolation, IBAN masking \& audit log redaction | `2.1.3`, `4.1.3`, `4.6.1`, `4.7.2` | `5.1.1`, `5.2.1` |

| \*\*NFR-10\*\* | Immutable audit log \& RBAC enforcement | `4.1.2`, `4.7.1`, `4.7.2` | `5.1.1`, `5.2.1` |

| \*\*NFR-11\*\* | Passenger submission usability (≤ 3 steps) | `2.2.3`, `4.2.4` | `5.2.2` |

| \*\*NFR-12\*\* | WCAG 2.1 Level AA accessibility | `2.2.3`, `4.1.5`, `4.2.4`, `4.3.5` | `5.2.2` |

| \*\*NFR-13\*\* | Greek \& English bilingual UI | `2.2.3`, `4.1.5`, `4.2.4`, `4.3.5` | `5.2.2` |

| \*\*NFR-14\*\* | Cross-browser \& responsive compatibility | `2.2.3`, `4.2.4`, `4.3.5` | `5.2.2` |

| \*\*NFR-15\*\* | Automated test coverage ≥ 80% | `3.2.1`, `5.1.1`–`5.1.4` | `5.2.3` |

| \*\*NFR-16\*\* | Containerized startup \& deployment package | `3.1.3`, `6.1.1` | `5.2.3`, `6.1.2` |

| \*\*NFR-18\*\* | EU-hosted infrastructure \& GDPR compliance | `3.2.2` | `5.2.1`, `6.1.2` |

## Conclusion

All 18 mandatory functional requirements of R1 are mapped to at least one WBS task.

The initial review identified five requirements needing more precise task descriptions: FR-03, FR-10, FR-21, FR-22, and FR-60.

The corresponding WBS tasks have been refined to explicitly address access restrictions, input validation, concurrency-safe claim acquisition, approval and payment conditions, and audit-event recording.

The requirements-to-WBS mapping is ready for review by the second team member before duration estimation and Gantt planning.

This review confirms planning coverage, not implementation or test completion.

