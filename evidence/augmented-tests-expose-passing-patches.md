---
name: Augmented tests exposed wrong patches the original tests passed
aliases: [UTBoost]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Adding generated tests to a coding benchmark's originals exposed wrong patches that had passed: 170 of 599 in Lite (28.4%) and 92 of 584 in Verified (15.7%); 36 instances had insufficient tests.

## Sources
- notes/items/arxiv-org-abs-2506-09289.md: UTBoost; GPT-4o first judges whether the original tests cover the issue, then adds tests and may not remove any; higher temperatures found extra cases at about $1.60 per instance; works only where some agent already passed, and every flag needs human confirmation

## History
- 2026-11-16 b16: created from UTBoost
