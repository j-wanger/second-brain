---
name: Replaying agent checks on buggy code cost 3.3% of wall time
status: dropped
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Replaying a repair agent's checks on the buggy code cost a median 11 seconds per rollout, 3.3% of wall time.

## Sources
- notes/items/arxiv-org-abs-2607-28871.md: cost of the B-state replay

## History
- 2026-11-16 b62: created, from arXiv 2607.28871; a check cheap relative to the run
- 2026-11-16 f-b62: dropped (verifier b62, log 9529): one check's cost, with nothing comparing gated and ungated checking, applies gate-only-when-checks-pay rather than supporting it; kept as an Implementations line there
