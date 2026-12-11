# R1 Requirements-to-WBS and Product Backlog Coverage

**Project:** Flight Claims Management System  
**Deliverables:** P1 traceability / P2 Product Backlog  
**Status:** Draft — pending review by both team members

## Summary

The 18 mandatory functional requirements (Must FRs) are mapped to:
1. At least one WBS task in `docs/d1-plan/wbs.md`.
2. At least one User Story in the P2 Product Backlog.

This is a planning traceability check. It does not mean that functionality has been implemented or tested.

## Requirements coverage matrix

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

**Coverage result: 18/18 Must FRs have both WBS task and User Story references.**

## WBS refinements requiring team confirmation

The previous P1 review identified the following requirements for more precise task descriptions. They should be checked against the current WBS during the team's P1 review:

| Requirement | WBS Task | Review point |
|---|---|---|
| FR-03 | 4.1.3 | Confirm all claim visibility and IBAN restrictions are explicit |
| FR-10 | 4.2.1 | Confirm all required fields and input validation are explicit |
| FR-21 | 4.3.2 | Confirm concurrent claim acquisition cannot create multiple owners |
| FR-22 | 4.3.3, 4.6.2 | Confirm amount limits, rejection rules and payment details are explicit |
| FR-60 | 4.7.1 | Confirm all mandatory audit events are included |

## Critical requirement: FR-24 / BR-06

- An approval amount above €400 requires a proposal.
- Confirmation must come from a different senior reviewer in the same team.
- A returned proposal requires a comment.
- The proposal and reviewer decisions must be recorded in the audit history.
- The related Product Backlog item is [US-12 — #16](https://github.com/SaraMiljkovic/flight-claims-management-system/issues/16).

## Conclusion

The current planning documents provide a traceability path for all 18 Must functional requirements from the specification to the WBS and the P2 backlog. The five WBS refinement points above remain explicit review items until both team members confirm the task descriptions.

This matrix confirms planning coverage only, not implementation or test completion.
