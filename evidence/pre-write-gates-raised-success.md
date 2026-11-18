---
name: Deterministic pre-write gates raised agent task success
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: report-repeat-success, as: evidence+}
---
Deterministic policy gates before each write raised task success from 29.6% to 42.0% (+12.4pp, P=0.0012), +12.3pp in a disjoint replication; pass^5 went from 8.0% to 26.0%.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: tau2-bench airline; gates written from the policy and scored on the same 50 tasks; a stronger model's gain (61.2% to 71.6%) has n=5, unreplicated; workshop paper

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-17 b120: Sources line from the Reason Less, Verify More code repo; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16829): Reason Less, Verify More repo Sources line removed; the paper note already cites these numbers from the same study
- 2026-11-17 f-b120: also attached evidence+ to report-repeat-success (verifier b120, log 16830): its pass^5 gap (8.0% to 26.0%) widens beyond the mean gain; replaces the near-duplicate gates-gain-grew-with-k
