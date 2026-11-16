---
name: Set the rerun threshold from the costs of each wrong call
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Rerun a failure when its calibrated flaky score exceeds tau* = (c_auto + c_fp) / (c_fp + c_fn); when escalating a flake costs far more than a rerun, tau* is near zero and always rerunning is right.

## Sources
- notes/items/arxiv-org-abs-2603-23054.md: Section 2; the always-rerun conclusion is the note's inference for cheap reruns

## History
- 2026-11-16 b41: created from the SCOUT flaky-triage paper
