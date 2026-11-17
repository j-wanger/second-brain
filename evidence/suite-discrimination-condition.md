---
name: Pass-count ranking holds only if tests discriminate on balance
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Summarise a generated suite's discriminating power as mu = p_u(1 - p01) - (1 - p_u)p00: test correctness rate times kill rate, minus wrong code passing wrong tests. Ranking candidates by pass count converges only when mu > 0.

## Sources
- notes/items/arxiv-org-abs-2506-03136.md: CURE Theorem 3.1, a proof, not a measurement; a larger mu needs fewer tests
- notes/items/gh-gen-verse-cure.md: repo note restates Theorem 3.1, bound about 1 - exp(-mu^2 m / 8)
- notes/items/gh-gen-verse-cure.md: Best-of-N in execute.py picks the code passing most generated tests, then grades it on hidden tests

## History
- 2026-11-16 b26: created from CURE
- 2026-11-16 b28: Sources line added, from the CURE repo
- 2026-11-16 b28: Sources line added, second line from the CURE repo (the pass-count selection rule)
- 2026-11-17 b94: Sources line from the CURE repo note
- 2026-11-17 f-b94: Gen-Verse CURE repository line removed (verifier b94, log 13828): eval.py shows only pass-count ranking, already recorded from gh-gen-verse-cure.md, and states no mu or convergence condition
