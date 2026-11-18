---
name: Inject a few experience cards, the direct parent's first
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Keep one immutable record per candidate, paired with its actual parent. Before each diagnosis, inject at most 3 cards of 2048 bytes: the direct parent's edit outcome first, then records matching the current failed tasks and edit targets.

## Sources
- sources/repos/rsi-gear__gear.md: experience.py; match scoring weights failed-task matches 6 and targets 5; unmeasured

## History
- 2026-11-18 b153: created from the Gear repo study
