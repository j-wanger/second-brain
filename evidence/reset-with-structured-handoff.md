---
name: Reset to a fresh agent with a structured handoff instead of compacting
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Instead of compacting in place, end the session and start a fresh agent from a structured handoff of the work so far.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: needed for one model whose early wrap-up compaction did not cure; dropped one model version later

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
