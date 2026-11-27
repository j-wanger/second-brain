---
type: owner
date: 2026-11-26
decision: verification/3
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification3-pending-question.md, as displayed; 558 words, SHA-256 5744829ba6c91fd813cceb28f4e093f77b19d6d57ca1a6ce9671f6e392f98803)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/3: what kind of check can establish that the work is right

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 3 of 11: what kind of check can establish that the work is right?**

I recommend choosing checks from the behavior and constraints we need to establish, combining methods where useful and keeping the effort proportionate to the consequences of a mistake.

In practice:

- Use concrete examples for known cases, broader rules for behavior that should hold across many cases, and suitable checks of interactions or sequences when order and state matter. These methods can complement one another. For sorting, a test can check the expected result for a particular list, while broader checks verify that the result is ordered and preserves the original elements. Having one expected answer does not make broader checks unnecessary; having a general rule does not make examples useless.
- Cover the relevant conditions and failure cases, using realistic examples, generated inputs, recorded cases or other suitable evidence. Check that a rule actually expresses the requirement and that the cases exercise it. Generating thousands of inputs is not useful if they never reach the behavior that matters. Respect the intended input domain, while checking invalid-input handling where that is part of the requirement. Do not quietly narrow the cases to make a failure disappear. No particular testing framework, random generator or fixed sample count is mandatory.
- For behavior over time, inspect enough of the sequence to establish the claim. For example, checking a dialog's final appearance does not establish that keyboard focus moved into it when it opened and returned correctly when it closed. A targeted interaction test, a suitable live monitor or a recorded sequence may suffice; a complete transcript or a new temporal-logic system is not automatically required. Distinguish a rule that was exercised and satisfied from one that never applied or could not be assessed. A clean final state does not excuse a prohibited action earlier in the run.
- Where judgment is needed, give the person or model clear criteria grounded in the agreed requirements and relevant context. Explain important distinctions, acceptable alternatives and how to handle uncertainty. Existing specifications or criteria may suffice; this does not mandate a separate model, a new rubric file or a stronger model to write every rubric. Keep reusable criteria inspectable in the existing records, and check that they do not invent requirements or merely reward one implementation. A judge's score is evidence only for what the judgment can support.
- Choose the judge and its criteria together by their performance on the intended work. Better wording can matter more than a larger model in some settings; neither model size nor agreement with another judge proves correctness. Keep the independent acceptance and remeasurement already agreed. A model judgment cannot replace a required enforceable guard.
- Group judgments when sharing evidence reduces cost without losing accuracy, coverage or a clear result for each requirement. Shared evidence is a useful reason to group them, not the only permissible arrangement or a guarantee of quality. Split work when the combined request hides omissions or mixes up evidence. Check that grouping has not dropped requirements, counted duplicates as extra support or let a good result on one requirement conceal a failure on another.

I would replace the draft's strict example-versus-property split, mandatory separately written rubric file, and shared-evidence-only batching rule with these checks of adequacy and actual outcomes.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the third of the eleven verification decisions. The approved verification/1 intent and basis, verification/2 independence and evidence use, the map controls and the harness-engineering output contracts stay in force; pending verification/4 to /11 prescriptions are not adopted. Not yet recorded in the Atlas (theme closeout).
