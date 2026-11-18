---
name: The agent files a report of its own failure and keeps working
status: dropped
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
A prompt addendum has the agent log its own failure through a tool on set triggers (user dissatisfaction, a repeated correction, 3+ attempts without progress), quoting the user and its failing output verbatim, then keep working.

## Sources
- sources/repos/cyrusagents__cyrus.md: failureModePromptAddendum.ts; verbatim quotes because paraphrased tickets were not actionable for on-call (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-17 f-b121: dropped, folded into the new idea agent-reports-its-own-failures as its Implementations line (verifier b121, log 16844)
