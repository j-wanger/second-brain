---
name: Prompts scoring 1.000 in search scored 0.775-0.820 on test
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Prompts selected by an evolutionary search under concentrated evaluation scored 1.000 on search accuracy but 0.775 to 0.820 on test, gaps of 0.180 to 0.225, read by the authors as overfit noisy search estimates.

## Sources
- sources/repos/moonriver0922__DSAI6707-PACE.md: outputs/gate2 results and GATE2_FAIRNESS_AUDIT.md; 3 seeds per arm; the same audit calls the comparison with random search unfair

## History
- 2026-11-18 b142: created from the PACE repo study
