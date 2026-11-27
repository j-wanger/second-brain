---
type: owner
date: 2026-11-26
decision: verification/11
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification11-pending-question.md, as displayed; 684 words, SHA-256 3181a295a70b9d9819be07c473904f8a72e81f4bc5be3a075e27f6f38badaf1f)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/11: when to improve, reduce or retire a check, and how exceptions end

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 11 of 11: when should we improve, reduce or retire a check, and how should exceptions end?**

I recommend keeping checks and exceptions useful without letting convenience erase their purpose:

• **Judge a check by its contribution, not just its popularity.** Distinguish whether a finding is correct, worth addressing and actually acted on. A valid problem may be deferred, fixed another way or missed by the recipient; an agent can also act on bad advice. Count missed defects, unnecessary blocks, severity, coverage and total effort alongside useful catches. A check that rarely fires may protect against a rare serious failure; absence of findings does not establish either usefulness or uselessness. Use proportionate evidence from existing records, representative cases or sampling rather than requiring a new tracker and calculated action rate for every check.

• **Fix the right problem before deciding what to remove.** A noisy check may need clearer wording, better scope, different placement, deduplication or a more reliable implementation. It may also deserve replacement, reduced frequency, an advisory role or retirement. Establish what requirement or failure it covers and what would cover that need after the change. Recheck affected behaviour and reliability under the rules we just agreed, including defects that filtering might hide. A higher acceptance rate, faster run or greener build alone does not establish improvement. Keep, change or remove an ordinary check within existing authority and acceptance requirements; this does not require a new permission prompt for every maintenance edit.

• **Manage review volume without hiding important findings.** Group duplicates and prioritize by consequence while keeping relevant details accessible. More findings can cost attention, but the evidence does not establish a universal finding cap or prove that fewer comments are better. Judge any filtering by useful findings lost as well as noise removed. A later edit to a named file or a mandatory “resolved” label is only a possible signal of action, not proof of a correct fix or the check's value.

• **Make exceptions explicit and appropriately scoped.** Distinguish a known-failure label from actually skipping a test, suppressing a finding or waiving a requirement. Record the reason, affected scope, responsibility for follow-up, any authority required and what coverage or protection remains. For a temporary exception, state what ends it or triggers review and what happens then. A lasting exclusion, such as an inapplicable platform test, can have a continuing justification and a condition for reconsideration instead of an arbitrary expiry date. Existing configuration and records may suffice; no new issue, dashboard or script is mandatory for each entry. A skipped or quarantined check must remain visible as such, with the coverage gap accurately reported.

• **Verify the exit instead of treating silence as repair.** Use code to check objective conditions where it helps; use an appropriate review where judgment is needed. A passing rerun, closed issue, elapsed date or quiet period alone does not prove a defect fixed. Consider whether the test actually ran, under relevant conditions and with enough observations for the claim; keep uncertainty when that evidence is weak. Distinguish a repaired defect, restored check, expired waiver, obsolete entry and intentionally removed test. When an authorized waiver expires, restore the required protection or block the affected action as its policy requires; do not silently renew it or mark the defect fixed. Missing or failed exit checks cannot supply evidence of repair or authority to extend a waiver.

• **Preserve the agreed control boundary and history.** Measurements and user frustration cannot let an improvement loop weaken its own permissions, guards, consent gates, budgets or stop controls. Protected changes still use the separately authorized path; an already-authorized expiry can execute within that scope. Deleting ordinary instruction text still follows the agreed owner-approval or behaviour-check requirement, including hard tasks and a weaker model where that route applies. Preserve the rationale and necessary evidence under existing retention rules, with a practical way to detect recurrence or undo a mistaken change where appropriate.

I would replace the draft's mandatory action-rate tracking and code-checked retirement for every entry with these requirements, and repair the check accordingly.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the last of the eleven verification decisions. The agreed control boundary (permissions, guards, consent gates, budgets and stop controls), the separately authorized path for protected changes, the ordinary-instruction deletion requirement and the approved verification/1 to /10 stay in force; pending decisions are not adopted. Not yet recorded in the Atlas (theme closeout).
