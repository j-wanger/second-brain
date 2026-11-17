---
name: Wake the agent only on a structured event state
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Wake the agent on a PR review only when the review's state field equals changes_requested; run one session per PR and queue later events with a visible queued comment.

## Sources
- notes/items/gh-cyrusagents-cyrus.md: EdgeWorker.ts near line 1550

## History
- 2026-11-16 b45: created from the Cyrus study
