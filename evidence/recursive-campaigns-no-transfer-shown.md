---
name: Recursive optimizer campaigns scored on training cases showed no transfer
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Recursive self-improvement campaigns on a 21-capsule cohort promoted on training cases, so they said nothing about generalization. A later check kept about 93% of one in-sample gain on 20 never-scored cases; another task could not resolve the effect.

## Sources
- sources/repos/twaldin__hone.md: README; one machine and one model route; the author states no result yet shows a self-improved optimizer does better on unseen tasks

## History
- 2026-11-18 b161: created from the hone repo note
