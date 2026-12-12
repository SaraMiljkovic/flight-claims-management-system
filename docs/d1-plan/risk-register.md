# Risk Register — Release 1 (R1)
## Flight Claims Management System

**Deliverable:** P1 — Project Planning  
**Scope:** Release 1 (R1 — MVP, 40 working days)  
**Scale:** Probability (P): 1 = Low, 2 = Medium, 3 = High | Impact (I): 1 = Low, 2 = Medium, 3 = High

---

## Identified Project Risks

| ID | Risk Description | P | I | Owner | Mitigation & Contingency Response | Measurable Trigger |
|---|---|---|---|---|---|---|
| **R-01** | **Four-eyes approval logic (`BR-06` / `FR-24`) exceeds estimated duration:** Enforcing different senior reviewers per team and proposal return loops (`4.4.1`–`4.4.3`, on the critical path) proves more complex than expected. | 2 | 3 | A | **Mitigation:** Design state machine early (`2.2.2`), apply PERT estimation to `4.4.2` and `4.4.3`, and write unit tests first. **Contingency:** Reassign non-critical history task `4.7.2` from `A` to `B`. | Progress of task `4.4.2` is `< 50%` at the end of its 2nd scheduled execution day. |
| **R-02** | **Unauthorized IBAN or claim exposure (`NFR-09` / `FR-03`):** Sensitive IBAN values or restricted claims become visible to handlers or appear in audit logs (`4.1.3`, `4.7.2`). | 2 | 3 | A | **Mitigation:** Enforce field-level masking/filtering at the data-access layer (`2.1.3`) and run mandatory role-isolation tests (`5.1.1`). **Contingency:** Halt deployment (`6.1.2`) and patch DTO serializers before sign-off. | Any automated authorization test in `5.1.1` or `5.2.1` exposes an IBAN or cross-team claim. |
| **R-03** | **Corporate SMTP server integration or rate-limit issues (`IF-01` / `C-02`):** Delays in credentials or blocking during email retry testing (`4.5.3`). | 2 | 2 | D | **Mitigation:** Configure and test staging SMTP connectivity early (`3.1.1`) and develop against a local mock SMTP container. **Contingency:** Switch staging to an isolated test mail relay while awaiting IT firewall rules. | Test email delivery to corporate SMTP fails during infrastructure verification (`3.1.1`). |
| **R-04** | **Delayed Product Owner feedback on UI and UAT (`A-02`):** The designated senior claims reviewer has limited availability to validate wireframes (`2.2.3`) or acceptance criteria (`6.2.3`). | 2 | 2 | PM | **Mitigation:** Schedule fixed weekly 1-hour review slots from Day 1 (`1.1.1`) and share wireframes 48 hours in advance. **Contingency:** Proceed with baseline specification rules and log open questions for the next weekly sync. | No PO sign-off received within `2` working days after submitting UI specifications (`2.2.3`). |