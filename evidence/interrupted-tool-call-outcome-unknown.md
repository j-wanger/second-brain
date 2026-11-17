---
name: Close an interrupted tool call as outcome unknown, never rerun it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On recovery, close each unfinished tool call as failed with one fixed text saying its external outcome is unknown, and let the model decide whether to check or retry; never rerun it silently.

## Sources
- notes/items/gh-omnara-ai-omnara.md: agentexecution/commands_runtime.go; model calls themselves retry up to eight times
- notes/items/gh-vercel-labs-durable-harness.md: Pi 1.0 commits a tool's intent before execute(); after a crash only tools marked replay-safe rerun, any other returns interrupted to the model

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-17 b69: attached vercel-labs/durable-harness
