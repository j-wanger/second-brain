---
name: Demand more trials when the success rate is near zero
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
When the observed success rate is below 1%, multiply the effective interval width (default factor 5) before testing the stop threshold, so rare successes get more chances to appear before stopping.

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: Section 2.2, _beta_ci_adaptive in optstop/rule.py; framed as the pass@k concern
- notes/items/icml-cc-virtual-2026-74528.md: workshop poster of the same paper; the slope rule is also tightened; this path was never exercised in the main grid
- sources/repos/UKGovernmentBEIS__optstop.md: optstop rule.py multiplies the interval width by a conservatism factor below a low-performance threshold

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
- 2026-11-17 b107: Sources line from the optstop repo
