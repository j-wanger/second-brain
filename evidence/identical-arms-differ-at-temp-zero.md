---
name: Identical arms differed by about the binomial standard error at temperature 0
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Two identical arms of one agent eval, run at temperature 0, differed by about the binomial standard error.

## Sources
- notes/items/gh-skillberry-ai-cap-evolve.md: cap-evolve's MEASUREMENT_FINDINGS.md: tau2 airline, gpt-oss-120b at temperature 0; one benchmark, one model
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md: at concurrency 8 two identical arms differed by 0.0778 against a predicted binomial SE of 0.0615 (ratio 1.27), on 10 tasks at n=10

## History
- 2026-11-16 b23: created from cap-evolve
- 2026-11-18 b156: Sources line from the cap-evolve repo study
