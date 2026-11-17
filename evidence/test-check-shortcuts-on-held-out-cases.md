---
name: Admit each mechanical check shortcut only after testing it on held-out real cases
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test each mechanical verification shortcut on held-out real cases before keeping it, and revert it when it gives false positives; one shortcut was reverted after 2 false positives in 18.

## Sources
- notes/items/arxiv-org-abs-2610-17724.md: code comments in the released verifier

## History
- 2026-11-16 b43: created from the Sauron evidence-first verifier paper
