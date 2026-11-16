---
name: Refuse a write to a record the agent has not read
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stateful gate refuses a write to any record not read this session, and its refusal names the read to call.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: src/gates/state/; its separate effect is not reported

## History
- 2026-11-16 b33: created from Reason Less, Verify More
