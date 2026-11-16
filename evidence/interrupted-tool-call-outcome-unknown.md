---
name: Close an interrupted tool call as outcome unknown, never rerun it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On recovery, close each unfinished tool call as failed with one fixed text saying its external outcome is unknown, and let the model decide whether to check or retry; never rerun it silently.

## Sources
- notes/items/gh-omnara-ai-omnara.md: agentexecution/commands_runtime.go; model calls themselves retry up to eight times

## History
- 2026-11-16 b37: created from Omnara
