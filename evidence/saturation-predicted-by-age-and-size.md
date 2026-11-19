---
name: Only age and test-set size predicted benchmark saturation
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
  - {to: plan-benchmark-retirement, as: evidence+}
---
Across 60 benchmarks, age and test-set size were the only consistent predictors of saturation (R^2 = 0.884); larger sets saturated less. Public against private, open against closed-ended (p=0.40) and templated (p=0.10) showed no meaningful difference.

## Sources
- notes/items/arxiv-org-abs-2602-16763.md: Section 4 and Appendix F; only 4 private benchmarks; the paper's claim that expert curation helps is qualitative and age-confounded (p=0.0017 shows curation groups differ in age, not saturation)

## History
- 2026-11-17 b76: created from the benchmark saturation study
- 2026-11-19 b168: attached to plan-benchmark-retirement as evidence+ (promotion pass): age predicted saturation and secrecy did not prevent it
