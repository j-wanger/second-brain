---
name: Rewarding tests only for passing correct code let more wrong code pass
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Rewarding generated tests only for passing correct code gave a wrong-solution false-pass rate of 42.2%, against 36.5% when tests were also rewarded for killing wrong solutions.

## Sources
- notes/items/arxiv-org-abs-2506-03136.md: CURE ablation of the tester reward

## History
- 2026-11-16 b26: created from CURE
