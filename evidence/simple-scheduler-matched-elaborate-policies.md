---
name: First-come scheduling nearly matched elaborate policies in replay
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Replaying eleven weeks of 1,286 items over 22 pools, age-only first-come scheduling gave 6.84 hours of priority-weighted flow time; plain priority, a hybrid rule and a weighted index gave 6.70, below a 15 percent promotion bar fixed beforehand; none shipped.

## Sources
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: replay of one fleet's recorded traffic, not a live deployment

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study
- 2026-11-18 f-b155: verifier b155 (log 20738): evidence+ moved from deterministic-baseline-first to cost-beside-accuracy (compare with simple baselines), since every replayed policy was a coded rule with no model call; 'three elaborate policies' reworded to 'plain priority, a hybrid rule and a weighted index'
