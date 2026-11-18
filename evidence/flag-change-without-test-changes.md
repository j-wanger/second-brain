---
name: Stop hook flags a non-trivial change with no test changes
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
At the agent's stop, compute the change's size level and the test files it touched; a non-trivial change that touches no test file becomes a finding. The hook skips itself when the host's stop-hook-active flag is set.

## Sources
- sources/repos/QoderAI__better-harness.md: review-trigger cli.mjs in Stop mode; finding change-test-evidence.large-change-without-tests; unmeasured

## History
- 2026-11-17 b103: created from the better-harness repo study
