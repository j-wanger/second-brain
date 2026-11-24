---
name: A waiting steer skips the unstarted sequential tool calls, each given a synthetic skipped result
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Never interrupt a running tool: when a sequential call finishes with a steer waiting, skip the unstarted sequential tail, giving each skipped call paired events and a synthetic result saying it did not run; never skip parallel batches.

## Sources
- sources/repos/openclaw__openclaw.md: docs/concepts/queue-steering.md; the skipped result reads 'Skipped to process an incoming message.'; unmeasured

## History
- 2026-11-23 b181: created from the OpenClaw repo study
