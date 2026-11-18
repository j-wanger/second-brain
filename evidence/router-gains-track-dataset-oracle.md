---
name: Router gains came mostly from coarse domain structure, missing rare right models
kind: finding
attached_to:
  - {to: route-on-early-turn-evidence, as: evidence+}
---
Leading query routers over 20 small models performed about alike and close to a per-dataset oracle, so their gains came mostly from coarse domain structure; a large gap to the per-query oracle remained where only a few models answered correctly.

## Sources
- sources/repos/ynulihao__LLMRouterBench.md: README performance setting, 15 datasets; stated qualitatively, numbers in figures and the paper only

## History
- 2026-11-18 b164: created from the LLMRouterBench repo study
