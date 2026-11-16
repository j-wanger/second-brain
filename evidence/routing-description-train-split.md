---
name: Tune a skill's routing description on labelled trigger queries
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Tune the one-line description that decides loading on about 20 labelled queries (half should-trigger, half near-miss should-not), 3 runs each, trigger threshold 0.5, a fixed 60/40 train/validation split, and keep the iteration with the best validation rate.

## Sources
- notes/items/gh-agentskills-agentskills.md: Agent Skills eval guidance; no measured results reported

## History
- 2026-11-16 b10: created from the Agent Skills spec
