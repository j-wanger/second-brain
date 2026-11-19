---
name: "A pairwise judge randomizes order and compares with frozen baseline outputs"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: vary-what-should-not-matter-to-a-judge, as: technique}
---
Randomize which candidate is A or B on every case, let the judge answer tie or both bad, treat both candidates as untrusted data, and judge every later variant against frozen baseline outputs, never a regenerated reference.

## Sources
- sources/repos/anthropics__skills.md: build-eval.md: regenerating the reference silently changes what win rate means between rounds (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
- 2026-11-19 f-b168: verifier b168 (log 22452): sibling check while moving order-swap techniques: its per-case A/B randomization controls order bias, so also attached to vary-what-should-not-matter-to-a-judge; kept on independent-verifier for the frozen-baseline part
