---
name: Report violation@k, the share of cases violating in any of k runs
kind: technique
attached_to:
  - {to: report-repeat-success, as: technique}
---
For a must-not rule, report violation@k: the share of cases that violate in at least one of k runs, the safety counterpart of pass@k, beside the all-k and mean rates.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench section 3.2, with case-cluster bootstrap intervals

## History
- 2026-11-16 b59: created from ARCBench
