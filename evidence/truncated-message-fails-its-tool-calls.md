---
name: Fail every tool call in a cut-off assistant message
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When an assistant message is cut off, fail all its tool calls unexecuted, since arguments salvage-parsed from a truncated message can validate while incomplete.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Pi, sections 6.2 and 7.4

## History
- 2026-11-16 b33: created from the Harness Engineering source study
