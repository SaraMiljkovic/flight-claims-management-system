# P4 — BPMN of the compensation claim process

Team 88 · Flight Claims Management System

Baseline: Flight Claims Requirements v1.5, §§2, 4–6, 11; assignment README (2026-12-10); Helpdesk P4 example (2026-12-03) as a documentation template, not as the source of claim rules. This is a design-only BPMN (`isExecutable="false"`) covering R1 and the required R2 escalation.

## 1. Deliverable contents

| File | Purpose |
|---|---|
| `README.md` | Diagram, element catalog, lifecycle, timers, escalation scenario, assumptions and review |
| `claim-process.bpmn` | Editable BPMN 2.0 XML |
| `img/claim-process.svg` | DI-derived vector preview for zooming |
| `img/claim-process.png` | PNG rendered from the vector preview; replace with native Modeler export before acceptance |

## 2. The diagram

**Process:** Compensation claim with independent second approval, from submission to payment or eligible rejection closure.

- **Passenger:** submit a claim (FR-10), provide information or communicate withdrawal (FR-23), submit one reasoned appeal (FR-13).
- **Claims Handler:** take unassigned claims from the own-team queue (FR-20/21), evaluate and decide on assigned claims (FR-22/23/24).
- **Senior Reviewer:** correct claim type with justification (FR-22, BR-05), assign/reassign own-team claims in R2 (FR-26), act as the assigned owner, independently confirm or return proposals (FR-24), and take authorized escalation action (BR-12).
- **Finance:** register payment date and bank transaction reference for an approved claim (FR-22). Bank transfers themselves are outside the system.
- **System:** validate input, route claims, persist transitions, enforce guards, audit, schedule timers and issue notifications. The deadline subprocess has nested System and Senior Reviewer lanes to distinguish automatic and human actions.
- **Director:** recipient of escalation notifications only; no in-system claim-handling task. The newer assignment README permits omission of lanes for notification-only roles; BR-13 explicitly defines administrative intervention outside the system.

![Compensation claim process](img/claim-process.png)

[Open the vector preview](img/claim-process.svg) · [Editable BPMN](claim-process.bpmn)

### How to read the diagram

The upper pool contains the main flow, generally left to right: submission, queue, ownership, review, approval or rejection, then closure. The information request and appeal paths loop back into review. The lower expanded event subprocesses handle deadline monitoring (left) and withdrawal messages (right). Dashed timer borders mean non-interrupting; solid borders on the information/appeal deadlines mean interrupting. A timer only terminates the attached waiting task where indicated, not the entire claim process. Zoom into the vector preview to read gateway labels. The Director receives notifications only, per BR-13 and the assignment README.

1. Submission creates SUBMITTED, routes the claim to its type-specific team and sends its identifier to the passenger (FR-10–12/31). A senior can correct the type with a reason before assignment, preserving SUBMITTED and rerouting if required (BR-05).
2. A handler takes an own-team claim, or a senior assigns it in R2. The system atomically records exactly one owner and sets IN_REVIEW (FR-21/26, BR-03/04). The queue/review gateways represent the next authorized user action; the non-executable model does not autonomously select actions.
3. The owner can request information (message required), reject (reason from list plus message), propose/approve a valid amount, correct type with a reason, or send a staff message. The review loop supports repeated information requests, correction of invalid amounts, and proposal returns.
4. AWAITING_INFO pauses the deadline clocks. A reply or 30 calendar days without a reply returns the claim to IN_REVIEW; automatic timeout is applied by the next periodic job (at least hourly).
5. A positive amount not exceeding EUR 600 (EUR 1,500 for baggage) is required. Up to EUR 400 the owner may approve directly. Above EUR 400, an independent same-team senior must confirm or return the proposal. FR-28 / BR-07 may suggest an amount in R2; deviation requires a reason. These suggestions do not override FR-22 limits.
6. A valid approval fixes the amount, and Finance registers payment before closure. A rejection allows one reasoned appeal within 30 calendar days unless the claim was withdrawn or an appeal has already been rejected. An eligible appeal restarts decision time and assigns an independent senior.
7. A withdrawal is a passenger message, never direct cancellation. The non-interrupting withdrawal-message event subprocess records the request and informs the owner/team. A SUBMITTED claim must first be taken/assigned; a PENDING_APPROVAL proposal must first be returned by an eligible senior; a withdrawal message in AWAITING_INFO is handled through the reply path. The current owner then rejects with the withdrawal reason and message. APPROVED claims cannot be withdrawn. Eligible rejection closure is applied on the next hourly job.

## 3. Process elements

All user tasks have their FR references in BPMN Documentation as well as their labels. The identifiers below are the XML IDs, allowing direct inspection in the source.

| BPMN element (ID and label) | Type | Lane | Requirements |
|---|---|---|---|
| `start` — Start | Start event | Passenger | FR-10 |
| `submit` — Submit claim [FR-10] | User task | Passenger | FR-10, FR-11 |
| `register` — Validate, set SUBMITTED; route & notify [FR-10/11/12/31] | Service task | System | FR-10–12, FR-31, FR-60 |
| `assignChoice` — Queue action? | Exclusive gateway | System | FR-21, FR-26, BR-04/05 |
| `take` — Take unassigned own-team claim [FR-20/21] | User task | Claims Handler | FR-20/21, BR-03/04 |
| `assign` — Assign own-team claim [FR-26, R2] | User task | Senior Reviewer | FR-26, BR-03/04 |
| `owner` — Owner role? | Exclusive gateway | System | BR-03 |
| `handlerReview` — Evaluate / message / decide [FR-22/23/24] | User task | Claims Handler | FR-22/23/24, BR-05/06 |
| `seniorReview` — Review as assigned owner [FR-22/23/24] | User task | Senior Reviewer | FR-22/23/24, BR-05/06 |
| `decision` — Owner action? | Exclusive gateway | System | FR-22/23/24, BR-05/06 |
| `ask` — Set AWAITING_INFO; send request; pause clock | Service task | System | FR-22/23/31, FR-40 |
| `reply` — Reply with information or withdrawal message [FR-23] | User task | Passenger | FR-23/32 |
| `infoTimeout` — 30 calendar days | Boundary timer | Passenger | §5.2 |
| `resume` — Set IN_REVIEW; resume clock; notify/audit | Service task | System | §5.2, FR-32/40/60 |
| `amount` — Valid amount? | Exclusive gateway | System | FR-22/28, BR-07 |
| `threshold` — Amount > €400? | Exclusive gateway | System | FR-24, BR-06 |
| `propose` — Set PENDING_APPROVAL; record proposer; notify seniors | Service task | System | FR-24/32/60, BR-06 |
| `confirm` — Independent same-team senior confirms or returns [FR-24; BR-06] | User task | Senior Reviewer | FR-04/24, BR-06 |
| `confirmChoice` — Senior decision? | Exclusive gateway | System | FR-24, BR-06 |
| `return` — Cancel proposal; set IN_REVIEW; notify owner | Service task | System | FR-24/32/60 |
| `approve` — Set APPROVED; lock amount; stop decision clock; notify | Service task | System | FR-22/24/31/60, BR-06 |
| `pay` — Register payment date & reference [FR-22] | User task | Finance | FR-22, BR-01 |
| `close` — Set CLOSED after payment; audit; notify | Service task | System | FR-22/31/60, BR-01 |
| `end` — End | End event | System | BR-01/02 |
| `reject` — Set REJECTED; record reason & message; stop clock; notify | Service task | System | FR-22/31/60, §5.2 |
| `eligible` — Appeal allowed? | Exclusive gateway | System | FR-13, §5.2 |
| `appeal` — Submit one reasoned appeal [FR-13] | User task | Passenger | FR-13 |
| `appealTimeout` — 30 calendar days | Boundary timer | Passenger | FR-13, §5.2 |
| `appealAssign` — Assign eligible least-loaded senior; IN_REVIEW; reset decision clock | Service task | System | FR-13/32/40/60, §5.2 |
| `autoClose` — Set CLOSED; audit; notify | Service task | System | §5.2, BR-01, FR-60 |
| `typeChange` — Apply BR-05; preserve state; route/reassign if allowed | Service task | System | BR-05, FR-26/40/60 |
| `message` — Record staff message; notify; stop first-response clock | Service task | System | FR-23/31/40 |
| `monitor` — R2 — Deadline monitoring (non-interrupting event subprocess) | Event subprocess | System | FR-40–43, BR-10–13 |
| `tick` — Due milestone | Start event | System | FR-40–42 |
| `check` — Check active clock, claim state & deduplication | Service task | System | FR-40–43, §6 |
| `kind` — Due milestone? | Exclusive gateway | System | BR-10–13 |
| `warn` — Warn owner or unassigned team [BR-10; FR-41] | Send task | System | FR-41, BR-10 |
| `first` — Notify seniors: assign within 2 business hours [BR-11] | Send task | System | FR-42, BR-11 |
| `dec` — Flag escalated; record breach [BR-12] | Service task | System | FR-42, BR-12 |
| `waitFirst` — 2 business hours | Intermediate catch timer | System | BR-11 |
| `firstCheck` — Required action done? | Exclusive gateway | System | BR-11 |
| `directorFirst` — Notify Director [BR-11/13] | Send task | System | BR-11/13 |
| `pending` — Pending approval? | Exclusive gateway | System | BR-12 |
| `seniorPending` — Await main confirm/return [FR-24; BR-06] | Receive task | System | FR-24, BR-06/12 |
| `seniorOther` — Reassign / correct type / message new date [FR-26/22/23; BR-12] | User task | Senior Reviewer | FR-22/23/26/42, BR-05/12 |
| `seniorDone` — Apply valid action / acknowledge main action; reschedule deadline | Service task | System | FR-40/42, BR-12 |
| `waitDay` — 1 business day | Boundary timer | System | BR-13 |
| `waitDayOther` — 1 business day | Boundary timer | Senior Reviewer | BR-13 |
| `directorDec` — Notify Director [BR-13] | Send task | System | BR-13 |
| `monitorEnd` — End | End event | System | BR-10–13 |
| `firstState` — Unassigned? | Exclusive gateway | System | BR-11 |
| `firstAssigned` — Notify owner + seniors: respond [BR-11] | Send task | System | FR-42, BR-11 |
| `decNotify` — Notify team seniors [BR-12] | Send task | System | FR-42, BR-12 |
| `stillMissing` — Still no senior action? | Exclusive gateway | System | BR-13 |
| `preType` — Correct type with reason [FR-22; BR-05] | User task | Senior Reviewer | FR-22, BR-05 |
| `preRoute` — Re-route SUBMITTED; recompute deadlines | Service task | System | BR-05, FR-12/40/60 |
| `recordOwner` — Set IN_REVIEW; record owner; notify | Service task | System | FR-21/26/32/60, BR-03/04 |
| `hourlyInfo` — Next hourly job | Intermediate catch timer | System | §5.2 |
| `hourlyClose` — Next hourly job | Intermediate catch timer | System | §5.2 |
| `withdraw` — Withdrawal message (non-interrupting event subprocess) | Event subprocess | System | FR-23, §5.2 |
| `withdrawStart` — Passenger withdrawal message [FR-23] | Start event | System (inherited withdrawal subprocess) | FR-23, §5.2 |
| `withdrawEligible` — Open and not approved? | Exclusive gateway | System (inherited withdrawal subprocess) | §5.2, BR-01 |
| `withdrawRecord` — Record message / flag; notify owner or team | Service task | System (inherited withdrawal subprocess) | FR-23, §5.2 |
| `withdrawEnd` — End | End event | System (inherited withdrawal subprocess) | §5.2 |

### Gateway conditions

The conditions are descriptive, not executable scripts. Each choice represents a validated user action or the authoritative claim state.

| Gateway | Outgoing conditions and destination |
|---|---|
| `assignChoice` — Queue action? | Handler takes → `take` ; Senior assigns (R2) → `assign` ; Senior corrects type → `preType` |
| `owner` — Owner role? | Handler → `handlerReview` ; Senior → `seniorReview` |
| `decision` — Owner action? | Request info; not withdrawn → `ask` ; Approve/propose; not withdrawn → `amount` ; Reject / withdrawal reason + message → `reject` ; Correct type + reason → `typeChange` ; Send staff message → `message` |
| `amount` — Valid amount? | Invalid → `owner` ; 0 < amount ≤ type cap → `threshold` |
| `threshold` — Amount > €400? | ≤ €400 → `approve` ; > €400 → `propose` |
| `confirmChoice` — Senior decision? | Confirm; eligible senior; not withdrawn → `approve` ; Return + mandatory comment; eligible senior → `return` |
| `eligible` — Appeal allowed? | First rejection; not withdrawn → `appeal` ; Appeal rejected or withdrawn → `hourlyClose` |
| `kind` — Due milestone? | 80% active deadline → `warn` ; First response overdue → `firstState` ; Decision overdue → `dec` ; Stale / already handled → `monitorEnd` |
| `firstCheck` — Required action done? | Assigned or responded, per breach type → `monitorEnd` ; Required action still missing → `directorFirst` |
| `pending` — Pending approval? | Yes → `seniorPending` ; No → `seniorOther` |
| `firstState` — Unassigned? | SUBMITTED → `first` ; IN_REVIEW; no first response → `firstAssigned` |
| `stillMissing` — Still no senior action? | No senior action and claim still active → `directorDec` ; Resolved / stale → `monitorEnd` |
| `withdrawEligible` — Open and not approved? | SUBMITTED / IN_REVIEW / AWAITING_INFO / PENDING_APPROVAL → `withdrawRecord` ; Other status: no withdrawal → `withdrawEnd` |

### Loops

- `preType` → `preRoute` → `assignChoice`: type correction while SUBMITTED.
- `reply` or `infoTimeout`/`hourlyInfo` → `resume` → `owner`: resume review.
- Invalid amount → `owner`; returned proposal → `owner`; valid appeal → `appealAssign` → `owner`.
- `typeChange` or `message` → `owner`: same-state correction or communication.
- `owner` and `assignChoice` act as exclusive routing/merge points; these alternative paths do not synchronize parallel tokens.

## 4. Claim lifecycle (§5.2)

| From | To | BPMN element(s) | Constraint |
|---|---|---|---|
| — | SUBMITTED | `submit` → `register` | Valid submission; route by claim type |
| SUBMITTED | IN_REVIEW | `take` / `assign` → `recordOwner` | Own team, one owner; senior assignment R2 |
| IN_REVIEW | AWAITING_INFO | `decision` → `ask` | Required message specifying information |
| AWAITING_INFO | IN_REVIEW | `reply` → `resume` or `infoTimeout` → `hourlyInfo` → `resume` | Reply or 30 calendar days without reply; periodic job for timeout |
| IN_REVIEW | APPROVED | `amount` → `threshold` → `approve` | Positive valid amount ≤ EUR 400 |
| IN_REVIEW | PENDING_APPROVAL | `threshold` → `propose` | Valid amount > EUR 400; preserve owner, record proposer |
| PENDING_APPROVAL | APPROVED | `confirm` → `confirmChoice` → `approve` | Senior of same team, different from proposer; no withdrawal request |
| PENDING_APPROVAL | IN_REVIEW | `confirm` → `confirmChoice` → `return` | Different same-team senior returns with mandatory comment; cancel proposal, preserve owner |
| IN_REVIEW | REJECTED | `decision` → `reject` | Owner supplies reason and message, including withdrawal reason when applicable |
| REJECTED | IN_REVIEW | `appeal` → `appealAssign` | Once, within 30 calendar days, reason required; least-loaded eligible senior, excluding rejecter, alphabetical tie-break |
| REJECTED | CLOSED | `eligible` / `appealTimeout` → `hourlyClose` → `autoClose` | No appeal by day 30, rejected appeal or withdrawal; next periodic job |
| APPROVED | CLOSED | `pay` → `close` | Finance records date/reference; no duplicate payment |

All other status transitions are forbidden (BR-01). CLOSED is immutable; new evidence requires a new claim referencing the previous one (BR-02). Message exchange, permitted IBAN correction, type correction, and reassignment are not separate lifecycle states. BR-05 type correction preserves status: R1 IN_REVIEW correction stays within the team; R2 cross-team correction assigns the least-loaded senior in the destination team, with alphabetical tie-break. `preType`/`preRoute` model SUBMITTED correction; `typeChange` models IN_REVIEW correction as part of the review path. A non-owner senior's authorized type correction during review is a concurrent same-state operation, documented by the guard rather than expanded as a separate user task. The diagram does not expand all optional R2/R3 features (e.g. flight-data integration or payment-file export).

## 5. Deadline monitoring and escalation

Business time: Mon–Fri 09:00–17:00 Europe/Athens, excluding official Greek holidays; one business day = eight business hours. Timer expressions refer to scheduler-computed dates, not literal engine configurations.

| Type | First response | Decision |
|---|---:|---:|
| Denied boarding | 4 business hours | 3 business days |
| Cancellation | 1 business day | 10 business days |
| Delay | 2 business days | 15 business days |
| Baggage | 2 business days | 20 business days |

First response is the first staff message, first transition to AWAITING_INFO, or decision, whichever happens first. Decision occurs on APPROVED or REJECTED. Both active clocks pause during AWAITING_INFO; PENDING_APPROVAL does not pause the decision clock. Type changes recalculate deadlines from submission with the new type; appeals restart decision time only. FR-43 supplies deadline/calendar configuration. Calendar-day information and appeal limits remain separate from business-time escalation.

| Rule | Timer / trigger (BPMN ID) | Kind | What follows and why |
|---|---|---|---|
| §5.2 | `infoTimeout` — `informationDeadlineAt` (30 calendar days from AWAITING_INFO) | Interrupting boundary | Stop waiting for the reply; `hourlyInfo` → `resume`. No closure. |
| §5.2 | `appealTimeout` — `appealDeadlineAt` (30 calendar days from REJECTED) | Interrupting boundary | Stop waiting for the appeal; `hourlyClose` → `autoClose` after rechecking eligibility. |
| §5.2 | `hourlyInfo`, `hourlyClose` — `nextHourlyJobAt` | Intermediate catch timer | Apply the automatic transition on the next job (at least hourly). |
| BR-10 | `tick` → `check` → `kind` → `warn` at 80% of either active deadline | Non-interrupting event subprocess | Notify owner or team; main work continues. |
| BR-11 (SUBMITTED) | `tick` → `firstState` → `first` at first-response breach | Non-interrupting event subprocess | Notify seniors to assign within two business hours; existing queue flow continues. |
| BR-11 (IN_REVIEW) | `tick` → `firstState` → `firstAssigned` at first-response breach | Non-interrupting event subprocess | Notify owner and seniors to respond within two business hours; existing review continues. |
| BR-11/13 | `waitFirst` — `firstEscalationDueAt` (2 business hours) | Intermediate catch timer in non-interrupting subprocess | `firstCheck` rechecks assignment or response according to the original breach subtype; `directorFirst` only if still missing. |
| BR-12 | `tick` → `dec` → `decNotify` → `pending` at decision breach | Non-interrupting event subprocess | Mark escalated, notify seniors. Pending approval: `seniorPending` observes main confirm/return. Otherwise `seniorOther` handles reassignment/type correction/new estimated date. |
| BR-13 | `waitDay` / `waitDayOther` — `decisionEscalationDueAt` (1 business day) | Non-interrupting boundary | `stillMissing` checks no senior action and active escalation; `directorDec` notifies Director. Senior and main work may continue. |

**Timer semantics.** Business-time dates are computed using the configured holiday calendar (FR-40/43), not fixed calendar-hour durations. The 80% warning is calculated from elapsed business time separately for each active clock. The symbolic `timeCycle` on `tick` represents recurring due milestones; calendar-day and next-job timers use symbolic `timeDate` bindings. These bindings document the design, rather than valid deployed engine expressions. A non-interrupting event subprocess is used instead of copying separate SLA boundary timers onto every active claim task. This also covers the first-response clock after assignment and decision monitoring during PENDING_APPROVAL, which the Flight Claims requirements explicitly require. The two-business-hour and one-business-day escalation windows use the Flight Claims policy, not the Helpdesk example's times.

- `nextBusinessDeadlineEvent`, `firstEscalationDueAt`, `decisionEscalationDueAt`, `informationDeadlineAt`, `appealDeadlineAt` and `nextHourlyJobAt` are conceptual scheduler bindings. The 30-day limits are anchored to the corresponding state entry; the next hourly job applies the automatic transition. The service revalidates the current state before changing it.
- The scheduler tracks claim identity, clock version and milestone. Due events are deduplicated and stale events ignored. After decision/closure or valid senior action, obsolete monitoring work must be cancelled or ignored. `seniorPending` observes the existing main-path action; `seniorDone` coordinates with the main workflow rather than repeating an approval. Any concurrent reassignment/type correction updates the authoritative ownership and main review activity atomically. This is a documented design contract, not executable orchestration logic tested in a BPMN engine.
- Notifications FR-31–33 are queued and retryable; email failure cannot block valid actions. Audit FR-60/61 records actor, time, changes and proposal/confirmation; actual IBAN values are excluded. Access is constrained by FR-03 / NFR-09. IBAN correction and payment-file export are not expanded in this main process.

## 6. Escalation scenario — Delay claim

Illustrative Delay claim; local time Europe/Athens. No actual claim data. Assume no AWAITING_INFO pauses, no type changes and no intervening senior action. Exclude weekends and the Greek holiday on 6 January. A working day is 09:00–17:00 (8 hours). Delay first response: 16 business hours; decision: 120 business hours. Warning: 80% = 96 business hours for decision.

| Step | Local time | Action / result | BPMN element | Rule |
|---|---|---|---|---|
| 1 | Mon 4 Jan 2027, 09:00 | Passenger submits Delay claim, routed to Delays team; both clocks start. | `submit`, `register` | FR-10–12, §6 |
| 2 | Mon 4 Jan, 10:00 | Handler takes ownership and sends first response. Claim IN_REVIEW; first-response clock stops, so no first-response warning or breach occurs. | `take`, `recordOwner`, `handlerReview`, `message` | FR-21/23, §6 |
| 3 | Wed 20 Jan, 17:00 | 96 of 120 business hours counted (12 working days); notify owner at 80%. Main review continues. | `tick`, `check`, `kind`, `warn` | BR-10 |
| 4 | Mon 25 Jan, 17:00 | 120 business hours counted (15 working days); no decision. Mark escalated, notify seniors; status remains IN_REVIEW. | `tick`, `check`, `kind`, `dec`, `decNotify`, `pending`, `seniorOther` | BR-12 |
| 5 | Tue 26 Jan, 17:00 | One more business day passes, with no senior action. Non-interrupting timer fires; recheck escalation; notify Director. | `waitDayOther`, `stillMissing`, `directorDec` | BR-13 |
| 6 | After notification | Director may intervene administratively outside the system. Claim remains escalated until an authorized decision. | `monitorEnd`; main review continues | BR-12/13 |

### Calendar calculation

Counted days 1–12: Jan 4, 5, 7, 8, 11, 12, 13, 14, 15, 18, 19, 20. Days 13–15: Jan 21, 22, 25. Day 16: Jan 26. First-response deadline would have been Jan 5 at 17:00, but the message at Jan 4 at 10:00 already satisfies it. No first-response warning is emitted. All times are scenario inputs to the conceptual business-calendar scheduler; verify the configured holiday calendar in a future implementation.

Expected final snapshot: IN_REVIEW, one owner, escalation flag true, no decision/payment, Director notified once for this breach. The Director has no claim transition action in the system. The senior task remains available after the non-interrupting timer. This is a manual trace of the design, not an engine/token-simulation result.

Calendar review: the 12th, 15th and 16th working days were independently recalculated as 20, 25 and 26 January 2027, respectively, using the stated holiday assumption. No engine simulation was performed.

## 7. Design simplifications and assumptions

- Non-executable model: no Camunda deployment, forms, workers or runtime integration is required. Gateway conditions, clock bindings and synchronization are documented design contracts.
- The diagram models the main claim lifecycle rather than every optional feature: flight-data retrieval, detailed BR-07 calculation, dashboard, payment-file export and general account administration are outside the expanded diagram. IBAN correction remains subject to §5.2; its actual value is not audited.
- Notification-only Director has no lane; notification occurs through send tasks. Routine FR-31/32 notifications are combined with service tasks and asynchronous retries per FR-33. The detailed architecture must remain consistent with P3.
- A non-owner senior's authorized type correction during review is a concurrent same-state operation, specified in the guard, not a separate expanded task. The first-response escalation branch observes the existing assignment/review task instead of creating a duplicate owner task. Pending approval escalation observes the same independent decision instead of creating another approval task.
- Concurrent events require atomic validation and deduplication against one authoritative claim record. This behavior is specified but not demonstrated by execution of the BPMN.
- R2 senior assignment, cross-team review reassignment and deadline monitoring are included for P4; they are inactive in R1. The native image export and peer review remain outstanding.

## 8. Review and acceptance

These are desk checks against the diagram and its documented guards, not executed tests.

| Scenario | Expected path / outcome |
|---|---|
| Valid EUR 400 | amount → threshold → approve → pay → close |
| EUR 401 | propose → confirm → approve only with different same-team senior |
| EUR 0 or above type cap | amount → owner; no approval |
| Self-confirmation or unauthorized return | confirm guard rejects; state unchanged |
| Proposal returned | return → owner; proposal cancelled |
| No information reply for 30 calendar days | infoTimeout → hourlyInfo → resume |
| Eligible appeal | appeal → appealAssign → owner; decision clock restarts |
| Duplicate or late appeal | no transition; rejection closes when eligible |
| Withdrawal while pending approval | withdrawal message → independent return → owner rejection → hourlyClose → autoClose |
| First response overdue, unassigned | first → waitFirst → firstCheck; Director only if assignment still missing |
| First response overdue, assigned | firstAssigned → waitFirst → firstCheck; Director only if response still missing |
| Decision overdue; no senior action | dec → decNotify → senior action wait → one business day → stillMissing → directorDec |
| Concurrent reply/timeout or decision/escalation | authoritative state revalidation and deduplication; no duplicate transitions |

### Reviewer checklist

- [ ] Import `claim-process.bpmn` in Camunda Modeler; confirm Problems shows 0 errors and inspect lanes and documentation.
- [ ] Check every §5.2 transition and reject illegal transitions under BR-01/02/06.
- [ ] Verify gateway labels, loops, timer types, business-time calculations, notification-only Director and all FR/BR references.
- [ ] Walk through the scenario in section 6; attempt token simulation if appropriate for the descriptive model, and document any limitation. No successful simulation is claimed.
- [ ] Replace `img/claim-process.png` with the native Modeler export from the final source; optionally export SVG natively too.
- [ ] Submit a Pull Request with `Refs #N`, obtain another member's review/approval, merge and create tag `d4` after acceptance.

### Validation scope

Revision 4 adds FR documentation to all 11 user tasks, an element catalog, gateway and timer tables, integrated scenario, assumptions and a review checklist. The BPMN diagram geometry and sequence flows are unchanged from revision 3. The diagram previews are derived from the same existing SVG; native export, BPMN XSD conformance, runtime concurrency and token simulation are not verified.
