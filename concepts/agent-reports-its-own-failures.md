---
name: A deployed agent can report its own failures as they happen
aliases: [failure self-report, agent files its own bug]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
---
A deployed agent can report its own failures on set triggers, such as a repeated correction or several attempts without progress, quoting the user and its failing output verbatim, then keep working on the request.

## Implementations
- sources/repos/cyrusagents__cyrus.md: failureModePromptAddendum.ts has the agent log a failure through a tool as a signal to the operating team, verbatim because paraphrased tickets were not actionable (unmeasured)

## History
- 2026-11-17 f-b121: created from the Cyrus repo study (verifier b121, log 16844: no idea covered an agent reporting its own failures, so the outcome is new; the reports go to on-call, not into re-run test cases); the technique agent-files-own-failure-report is folded in
