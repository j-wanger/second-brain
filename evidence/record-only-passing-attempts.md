---
name: Keep only passing attempts; reject identical resubmissions for free
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
In a budgeted retry loop, reject a diff identical to an earlier attempt without charging an attempt, record only patches that pass the tests, and keep the best by measurement.

## Sources
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent loop controller, 5 attempts; fastest passing patch wins

## History
- 2026-11-16 b33: created from PerfAgent
