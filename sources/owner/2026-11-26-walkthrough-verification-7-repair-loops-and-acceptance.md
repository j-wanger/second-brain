---
type: owner
date: 2026-11-26
decision: verification/7
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification7-pending-question.md, as displayed; 628 words, SHA-256 242b13c1f9aab4ad402ae32ca5faf3ccf9df085e4c5b441b4be11dc985c6ef54)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/7: what a repair loop learns from a check, and what is enough to accept the result

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 7 of 11: what should a repair loop learn from a check, and what is enough to accept the result?**

I recommend giving the agent useful, trustworthy feedback and accepting the result against the actual requirements, with the independence and coverage the consequences require.

In practice:

- **Return evidence the agent can act on.** Identify the failed requirement or case, expected and observed behaviour, and the relevant version and conditions. Include enough detail to investigate; a short report with access to the underlying evidence may suffice. Distinguish observed facts from a proposed diagnosis. Feedback does not need to expose every test's source, but hiding useful detail solely to make a check appear independent can make repair harder.
- **Investigate the failure before treating it as a code defect.** The implementation, test, requirement, environment or checking process may be wrong; leave an uncertain cause uncertain. Safe, bounded reruns or comparisons with the unchanged version can help. Record mixed outcomes and what changed: a passing retry does not prove the previous failure was harmless or that an edit fixed it. Flaky behaviour can reveal a real product bug. Do not silently hide it, declare success or remove a required gate; any permitted quarantine or replacement must preserve the evidence and make the remaining coverage gap clear. Labelled uncertain results can still help diagnosis.
- **Allow legitimate repairs to tests as well as code.** An agent's own tests are useful working material and may contain wrong expectations. Correct them using the requirements and supporting evidence, with the applicable review. Do not delete assertions, copy the current output into expectations, disable controls or invent exceptions merely to get a pass. Tests and code agreeing is not sufficient assurance when both share the same mistake. Changes to protected checks still follow their separate authorized path.
- **Keep acceptance broader than the immediate repair target.** Check the intended outcome, relevant regressions, interactions and constraints; passing the case that prompted an edit does not establish all of these. Preserve the independent acceptance already required by our agreed controls. A separate review, existing regression suite, properties, fresh cases or held-out tests may supply the needed evidence. Hidden tests are useful where repeated tuning or an evaluation's generalization claim needs them; they are not mandatory for every task. They must express the agreed requirements and remain protected where independence depends on it. Once their outcomes guide revisions, those cases are development evidence, not untouched holdout evidence; renew or qualify the claim accordingly. Keeping test source secret while feeding back its results does not avoid this.
- **Give the agent a workable path and an honest stopping point.** Small, checkable steps can help, but every intermediate edit need not compile or pass: reproducing a bug with a failing test is legitimate. Keep temporary failures contained and restore the required checks before acceptance or exposure. Bound repair effort by existing limits; continue, restart, change approach or report blocked or incomplete work according to the evidence. Exhausted retries and confidence alone do not establish success or authorize bypassing a guard.
- **Judge whether the loop actually helps.** Assess real fixes alongside regressions, false alarms, repeated failures and total effort. A written diagnosis is useful when it improves the next attempt; it is not a compulsory extra call or proof of the cause. Preserve useful failed attempts and partial findings with their status. Do not promote an untested explanation or an apparent success into verified reusable knowledge; the memory and instruction-admission rules still apply.

I would replace the draft's blanket requirements for unseen acceptance tests, withholding all uncertain results and passing every intermediate step with these distinctions. The check should cover useful repairs, misleading feedback, mistaken tests, regressions, exhausted retries and honest blocked outcomes.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the seventh of the eleven verification decisions. The agreed independent acceptance, memory and instruction-admission rules and the approved verification/1 to /6 stay in force; pending improving-the-harness decisions and verification/8 to /11 are not adopted. Not yet recorded in the Atlas (theme closeout).
