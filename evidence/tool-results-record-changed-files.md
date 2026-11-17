---
name: "Each tool result records the files it changed"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Run coding tools in a sandbox, never on the driving machine, and record in each tool result the files it changed, so a reopened session rebuilds the workspace from the log.

## Sources
- notes/items/gh-vercel-labs-durable-harness.md: hw.workspace details; just-bash or per-session Vercel Sandbox

## History
- 2026-11-17 b69: created from vercel-labs/durable-harness
