---
id: improving-the-harness/1
theme: improving-the-harness
question: Where to make the fix
status: proposed
ideas:
- close-the-production-loop
- fix-the-class-at-a-shared-point
- grow-the-harness-from-agent-asks
- localize-the-edit-site
---
**Default:** When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner [[fix-the-class-at-a-shared-point]]. Inside a prompt or skill, locate the part behind the failure by contrasting actions in failing and passing runs, and edit only there [[localize-the-edit-site]]. Requests for change can also come from the agent: what it asks for in real sessions [[grow-the-harness-from-agent-asks]], or its own reports on set triggers [[agent-reports-its-own-failures]].
**Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]]. Case-by-case fixes are re-derived each time, and rewrites from whole-run feedback fix one task and break others.
**Changes when:** the failure has been seen once. One case earns a stored note, independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 1; ideas placed by the principles dry run (review/principles/)
