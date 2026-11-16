---
name: "Agents broke repository rules even with the rule file in context"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Over 8,000 runs, coding agents violated 43.1% of applicable repository rules; supplying the rule file raised compliance 8.75 points, and 33% still broke with 99.6% of the rule file in context.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: several rules unpassable by any agent inflate the rates; 64% of checkers approximate

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
