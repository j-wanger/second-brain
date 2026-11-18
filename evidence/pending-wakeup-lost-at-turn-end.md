---
name: A scheduled wakeup was lost when the runner closed at turn end
kind: finding
attached_to:
  - {to: turn-end-is-not-work-end, as: evidence+}
---
In the default cold mode an agent-scheduled wakeup never fired: the runner closed the agent's input on the turn's result, and the CLI was gone 49s before the wakeup. Result messages with and without pending work showed zero differences.

## Sources
- sources/repos/cyrusagents__cyrus.md: CYPACK-1310 test drive; one cold and one warm run plus a three-scenario SDK harness on one SDK version

## History
- 2026-11-17 b121: created from the Cyrus repo study
