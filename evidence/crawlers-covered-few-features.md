---
name: State-exploring crawlers covered few user features
kind: finding
attached_to:
  - {to: behaviour-coverage-against-intent, as: evidence+}
---
On eight instrumented web apps, a feature-inferring test generator reached mean feature coverage of 79% (precision 0.55, F1 0.62); a state-exploring crawler reached 12% and a browsing agent 9.5%.

## Sources
- notes/items/arxiv-org-abs-2408-01894.md: AutoE2E Sec. V; no bug detection or repeat runs measured, and the baselines were not built for this task

## History
- 2026-11-16 b70: created from AutoE2E
