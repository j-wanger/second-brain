---
name: "Write agent-controlled text into CI output with an unpredictable delimiter"
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
After an agent step, parse its transcript with code, pair each tool call with a result reporting a timeout, and write the timed-out commands to CI output under a random delimiter, since the command text comes from the agent.

## Sources
- sources/repos/voidzero-dev__vite-plus.md: .github/scripts/agent-command-timeouts.ts; a later job opens an issue from the list (unmeasured)

## History
- 2026-11-18 b162: created from the Vite+ repo study; text the agent wrote cannot end the CI output block early
