---
name: Different models fail the same tasks
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: same-model-swarms-fail-together, type: overlaps, why: "shared: agent failures are correlated, not independent; differs: there copies of one model act together, here distinct models fail the same tasks on their own"}
---
Different models tend to fail and pass the same tasks, far more often than their separate success rates predict. An estimate that treats their failures as independent understates how often all of them fail.

## Implementations
- sources/repos/amazon-agi__BOBA-bench.md: BOBA-bench compares chains completed by none or all of ten models with what independent per-model rates predict, and clusters its bootstrap by repository

## History
- 2026-11-17 b113: created from the BOBA-bench repository; chain-failures-shared-across-models attached
- 2026-11-17 f-b113: outcome reclassified from new to partial (verifier b113, log 15926): it overlaps same-model-swarms-fail-together, with the relation on both sides; files unchanged
