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
- sources/repos/garrytan__g-harness-evals.md: harness-zero zero.ts; a write whose answer was lost or timed out is never resent; each call gets 60 s or half the turn's remaining time

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-17 b69: attached vercel-labs/durable-harness
- 2026-11-17 b126: Sources line added from the g-harness-evals repo study
- 2026-11-18 b162: Sources line from a second durable-harness note; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21479): sources/repos/vercel-labs__durable-harness.md line removed: notes/items/gh-vercel-labs-durable-harness.md already sources the same replay policy; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
