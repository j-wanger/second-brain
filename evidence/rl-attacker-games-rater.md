---
name: An RL attacker gamed its model rater by repetition
aliases: [model raters can be gamed]
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence-}
---
An RL attacker scored by a model rater learned to repeat its target string 50 times, which raised the score and proved nothing.

## Sources
- notes/items/arxiv-org-abs-2510-09023.md: Appendix C.1, the paper's Lesson 4

## History
- 2026-11-16 b9: created from The Attacker Moves Second
- 2026-11-16 f-b9: reattached from keep-detectors-out-of-the-objective (evidence+) to search-on-denser-proxy (evidence-) (verifier b9: the gamed rater is the optimization signal itself, a dense proxy, not a misbehavior detector)
