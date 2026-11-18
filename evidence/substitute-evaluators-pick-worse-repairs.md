---
name: Substitute evaluators picked repairs worth less to the deployed agent
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Greedy replay lost 0.08-0.13 (ALFWorld) and 0.06-0.13 (WebShop) of repair value; a 14B model at equal budget lost 0.25 and 0.07. Twenty 14B rollouts per candidate were worth about one or two of the 7B agent's own.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: Sections 4-5; 7-8B open models, text games, single-step repairs; Holm-corrected pre-specified tests
- notes/items/arxiv-org-abs-2610-38610.md: saturation: a stronger model often succeeds unaided where the weak one needs help, so its gains are near zero where they matter; this explains part of the loss, not all
- sources/repos/lyj20071013__repairs-for-whom.md: repo manuscript and data, 240 failures and 6,071 candidate repairs; twenty 14B rollouts reach 0.63, one deployed rollout's value, at 31-39 times its GPU time

## History
- 2026-11-16 b11: created from Repairs for Whom
