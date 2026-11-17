---
name: Separate QA passes cost a small share of a build and caught stubbed features
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In one app build costing $124.70 over 3 h 50 min, three separate QA passes cost $10.39 in total and caught undraggable clips, stubbed recording and missing effect editors. One run, no variance.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: one run on a simplified harness

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
