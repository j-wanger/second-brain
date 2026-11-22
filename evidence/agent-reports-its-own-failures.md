---
name: "A deployed agent can report its own failures as they happen"
kind: technique
attached_to:
  - {to: no-silent-failure, as: technique}
---
A deployed agent can report its own failures on set triggers, such as a repeated correction or several attempts without progress, quoting the user and its failing output verbatim, then keep working on the request.

## Sources
- sources/repos/cyrusagents__cyrus.md: failureModePromptAddendum.ts has the agent log a failure through a tool as a signal to the operating team, verbatim because paraphrased tickets were not actionable (unmeasured)

## History
- 2026-11-22 b176: demoted from idea agent-reports-its-own-failures: second-source pass: one source (Cyrus); no second system has an agent report its own failures, and no-silent-failure's claim covers this way of making a deployed agent's failure visible; both verifiers accepted
