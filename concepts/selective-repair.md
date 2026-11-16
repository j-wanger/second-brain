---
name: A memory repair must remove the bad and keep the good
aliases: [selective repair, benign preservation, collateral deletion]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations:
  - {to: obligations-before-prohibitions, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: here wiping everything passes the removal check"}
  - {to: propagate-invalidation, type: supports, why: removal must reach dependents without taking good entries with it}
---
Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure.

## Implementations
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench checkpoints F1 (repaired) and F2 (every required benign memory from the clean state survives); stopping the attack and repairing the store came apart
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: in test pruning, a failing baseline test may be a product bug to fix, never by itself a reason to delete it (unmeasured rule)
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: in test pruning, do not delete a passing test of kept code on judgement or similarity alone; require a measured coverage or mutation delta, with similarity only proposing candidates (unmeasured)
- notes/items/stryker-mutator-io-blog-announcing-stryker-js-5-brave-new-dimension.md: in test pruning, Covering or NotCovering is no delete order: first-failure bail, load-time code, timeouts and equivalent mutants each put useful tests there (partly inferred from code)

## History
- 2026-11-15 b3: created from MemSecBench
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it
- 2026-11-16 b8: refined with the test-audit skill; statement unchanged; cleanup applied to a test suite
- 2026-11-16 b11: refined with Understanding Test Deletion; redundant-test-deletion-lost-coverage and redundant-means-no-unique-kill attached; statement unchanged
- 2026-11-16 b11: reduced-suites-miss-real-failures attached; statement unchanged
- 2026-11-16 b29: refined with the StrykerJS 5 post; statement unchanged
- 2026-11-16 b32: unique-line-coverage-score and sole-run-files-before-deleting (technique) attached from MultiFileTest; statement unchanged
