---
name: A scheduled task's script decides whether to wake the model
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Let a scheduled task carry a bash gate script whose last output line decides whether to wake the agent; a false decision marks the run handled without waking it, at zero tokens.

## Sources
- sources/repos/nanocoai__nanoclaw.md: scheduling/task-script.ts (30 s timeout, 1 MB output cap) and cli/resources/tasks.ts; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
