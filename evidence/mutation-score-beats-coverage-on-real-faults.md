---
name: Mutation score tracks real-fault detection better than coverage
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Mutation score correlated with real-fault detection more strongly than statement coverage in 4 of 5 Java programs (not Time, p > 0.2), and stayed large with coverage controlled, except on Closure.

## Sources
- notes/items/homes-cs-washington-edu-mernst-pubs-mutation-effectiveness-fse2014-abstract-html.md: Just et al., FSE 2014, 35,141 generated suites; point-biserial and rank-biserial correlation

## History
- 2026-11-16 b29: created from Just et al., FSE 2014
