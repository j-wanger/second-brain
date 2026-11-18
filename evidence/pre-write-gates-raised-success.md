---
name: Deterministic pre-write gates raised agent task success
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Deterministic policy gates before each write raised task success from 29.6% to 42.0% (+12.4pp, P=0.0012), +12.3pp in a disjoint replication; pass^5 went from 8.0% to 26.0%.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: tau2-bench airline; gates written from the policy and scored on the same 50 tasks; a stronger model's gain (61.2% to 71.6%) has n=5, unreplicated; workshop paper
- sources/repos/cvikasreddy__reason-less-verify-more-code.md: results/bootstrap_significance.md: paired task-level bootstrap; the 24 non-firing tasks gained +5.0pp, which does not exclude zero

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-17 b120: Sources line from the Reason Less, Verify More code repo; statement unchanged
