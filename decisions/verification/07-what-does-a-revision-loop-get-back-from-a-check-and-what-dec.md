---
id: verification/7
theme: verification
question: What does a revision loop get back from a check, and what decides acceptance?
principle: Ground each revision loop in an outside check that names the failing case and is not flaky, and accept the result only on tests the loop never saw.
check: 'Inspect the loop''s feedback and its acceptance step. PASS: failure output given to the agent names the failing test or case and its assertion; tests known to be flaky are rerun or quarantined before their result reaches the agent; final acceptance runs a test or task set stored outside the agent''s access and never returned in its feedback (for a one-off task, checker tests written from the agreement; for harness candidates, one the proposer never saw outcomes on). PARTIAL: feedback and flake handling are met, but acceptance uses the same tests or verifier the loop answered to. GAP: the loop stops on the agent''s own judgement or self-written tests alone. For a one-off task whose cost level under [decision: "Which controls should an agent action get, given what it costs to get it wrong?"] needs no independent check, missing held-out checker tests are noted, not scored.'
status: proposed
ideas:
- feedback-names-the-failure
- flaky-results-mislead-agents
- refine-to-green-overfits
- self-correction-needs-external-signal
- own-unchecked-output-compounds
- revise-self-tests-or-code
- green-steps-or-the-agent-cheats
loose:
- verbal-reflection-on-failure
from:
- verification/9
audit: passes
---
**Default:** Ground each revision loop in an outside check that names the failing case and is not flaky, and accept the result only on tests the loop never saw. Tests the loop saw, including self-written ones and agreed done tests it ran, never replace held-out ones; for a one-off task the held-out set is the checker's tests written from the done agreement and never returned to the loop. Harness-improvement candidates, whose task sets the proposer saw, need fresh runs or a held-out set before acceptance under [decision: "What evidence accepts a candidate change?"]. Give a coding agent steps that each build and pass, or it deletes tests or fakes the implementation.
**Why:** A loop revising until a given test passes fits that test, and without an outside signal wrong success labels poison what it learns; agents also read flaky results as signal and credit unrelated edits. With no small step that keeps tests passing, a coding agent deletes tests or fakes the implementation.
**Changes when:** Returned failure detail is being gamed on your runs (naming failing tests across retries raised special-casing; feedback rounds spread hacks): let the held-out acceptance check carry the decision and measure gaming there.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: check: held-out checker tests for a low-cost one-off task noted, not required; the cost-of-error decision sets how much verification it needs
