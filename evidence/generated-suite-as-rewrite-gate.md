---
name: A small generated suite caught more behaviour changes than repo tests, with some false alarms
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 470 rewrites of eight agent modules, a small mutation-strong generated suite rejected 59.9% of behaviour-changing rewrites against 25.3% for the repo's tests, but falsely rejected 4.0% (10 of 253) of behaviour-preserving ones; repo tests rejected none.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: section 5.3; a decision took 3.5 s against 5.9 s; rewrites from one model, labelled at kappa 0.74, one suite per module; about 40% of behaviour changes still passed

## History
- 2026-11-16 b56: created from TeSearch
