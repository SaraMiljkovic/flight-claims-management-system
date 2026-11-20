
# R1 Requirements-to-WBS Coverage Review

**Project:** Flight Claims Management System
**Deliverable:** P1
**Status:** Draft — pending team review

## Summary

All 18 mandatory functional requirements have at least one
corresponding task in the proposed WBS.

Initial assessment:
- 13 requirements adequately mapped.
- 5 requirements require more precise task descriptions.
- No Must requirement is completely unmapped.

## Required WBS Refinements

| Requirement | WBS Task | Required Action |
|---|---|---|
| FR-03 | 4.1.3 | Specify all claim visibility and IBAN restrictions |
| FR-10 | 4.2.1 | Include complete input validation |
| FR-21 | 4.3.2 | Specify concurrency-safe claim acquisition |
| FR-22 | 4.3.3, 4.6.2 | Include amount limits, rejection rules and payment details |
| FR-60 | 4.7.1 | Specify all mandatory audit events |

## Critical Requirements

FR-24 / BR-06:
- Approval amount > EUR 400 requires a proposal.
- Confirmation must come from a different senior
  reviewer in the same team.
- A returned proposal requires a comment.
- The proposal and reviewer decisions must be audited.

## Conclusion

All 18 mandatory functional requirements of R1 are mapped to at least one WBS task.

The initial review identified five requirements needing more precise task descriptions: FR-03, FR-10, FR-21, FR-22, and FR-60.

The corresponding WBS tasks have been refined to explicitly address access restrictions, input validation, concurrency-safe claim acquisition, approval and payment conditions, and audit-event recording.

The requirements-to-WBS mapping is ready for review by the second team member before duration estimation and Gantt planning.

This review confirms planning coverage, not implementation or test completion.
