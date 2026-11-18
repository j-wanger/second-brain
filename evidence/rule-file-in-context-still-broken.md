---
name: "Agents broke repository rules even with the rule file in context"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Over 8,000 runs, coding agents violated 43.1% of applicable repository rules; supplying the rule file raised compliance 8.75 points, and 33% still broke with 99.6% of the rule file in context.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: several rules unpassable by any agent inflate the rates; 64% of checkers approximate
- sources/repos/dangtruong01__swe-cc-arxiv.md: repo README: two scaffolds resolved 81.4-83.9% of tasks but met 55.7-58.2% of applicable policies finding docs themselves, 64.4-67.0% when handed them; each cell run once

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
- 2026-11-17 b121: Sources line from the SWE-CC repo study
