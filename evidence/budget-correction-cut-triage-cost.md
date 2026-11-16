---
name: Correcting censored flaky labels cut calibration error and triage cost
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Training a rerun-or-escalate scorer on R=3 labels against an R=8 oracle, budget correction cut calibration error from 0.320 to 0.027 and decision cost from 757.4 to 591.7; on TiDB, cost fell from 60.0 to 45.8.

## Sources
- notes/items/arxiv-org-abs-2603-23054.md: main data is simulated fault injection; 89.1% of GitHub Actions episodes had no observed rerun, and the authors flag selection bias on the rest

## History
- 2026-11-16 b41: created from the SCOUT flaky-triage paper
