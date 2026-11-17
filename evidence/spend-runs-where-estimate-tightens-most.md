---
name: Spend extra runs on the system whose estimate they tighten most
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before adding runs, compute from the old and new sample sizes how much each system's added runs tighten the comparison estimate, and spend them where the gain is larger.

## Sources
- sources/repos/Kaleidophon__deep-significance.md: deepsig/sample_size.py; the README's example: two runs give 1.15 on one system against 1.06 on the other (unmeasured)

## History
- 2026-11-17 b97: created from the deep-significance repo study
