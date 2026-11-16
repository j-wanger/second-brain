---
name: Some agents put their own text in user-role messages
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Two of five coding agents put agent-authored text in user-role messages and inserted fake assistant turns, so harness instructions were not confined to the system role.

## Sources
- notes/items/arxiv-org-abs-2610-37332.md: Sec. 5; observed placement, no effect measured

## History
- 2026-11-16 b19: created from the instruction-stack census
- 2026-11-16 f-b19: moved from content-keeps-its-trust-tier to record-harness-version beside the other hidden-input census findings (verifier b19, log 2258: harness-authored text in user and assistant roles is not lower-trust content promoted, and no effect was measured)
