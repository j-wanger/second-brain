---
name: Pass/fail test feedback alone made an optimizing agent timid
kind: finding
attached_to:
  - {to: obligations-before-prohibitions, as: evidence+}
---
With only pass/fail test feedback, a code-optimization agent's GSO Opt@1 fell from 33.3 to 24.5 while correctness rose from 91.2 to 96.1.

## Sources
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent Table II, single runs

## History
- 2026-11-16 b33: created from PerfAgent
