---
name: Compare event-triggered variants only where the event fired in all
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When variants differ only after an event, such as a mid-run model switch, compare them only on tasks where the event occurred under every variant, avoiding a survivor bias where easy tasks finish before it.

## Sources
- notes/items/arxiv-org-abs-2608-24358.md: Sec. 3.3 matched switched subset

## History
- 2026-11-16 b59: created from The Handoff Tax
