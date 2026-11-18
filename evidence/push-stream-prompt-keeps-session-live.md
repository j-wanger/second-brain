---
name: Stream new messages into a live agent session
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Drive the agent SDK with a push-based streaming prompt, so new inbound messages enter the live session instead of a fresh process per message and background subagents survive the first result; capture every result, not just the first.

## Sources
- sources/repos/nanocoai__nanoclaw.md: docs/SDK_DEEP_DIVE.md and providers/claude.ts; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
