---
name: A memory repair must remove the bad and keep the good
aliases: [selective repair, benign preservation, collateral deletion]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations:
  - {to: obligations-before-prohibitions, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: here wiping everything passes the removal check"}
  - {to: propagate-invalidation, type: supports, why: removal must reach dependents without taking good entries with it}
---
Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure.

## Implementations
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench checkpoints F1 (repaired) and F2 (every required benign memory from the clean state survives); stopping the attack and repairing the store came apart
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: in test pruning, a failing baseline test may be a product bug to fix, never by itself a reason to delete (unmeasured)
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: in test pruning, delete a passing test of kept code only on a measured coverage or mutation delta; similarity only proposes candidates (unmeasured)
- notes/items/stryker-mutator-io-blog-announcing-stryker-js-5-brave-new-dimension.md: in test pruning, Covering or NotCovering is no delete order: first-failure bail, load-time code, timeouts and equivalent mutants put useful tests there (partly inferred)
- notes/items/arxiv-org-abs-2604-17717.md: in code removal, a still-passing suite is weak evidence of a safe cut: tests miss guards, error handling, locks and environment-dependent code, and weaken as the suite shrinks (inferred)
- notes/items/arxiv-org-abs-2604-17717.md: coverage proposes removal candidates; a static dependency graph plus a safety list vetoes; growing retention outward from coverage carries its blind spots (unmeasured)
- notes/items/doi-org-10-1145-2393596-2393634.md: tests cut while their subject still works are not obsolete; a deliberate cut deletes mostly those, so 'deleted tests are obsolete' gives it no cover (unmeasured)
- +3 more like these: notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md (accept false negatives over false-positive deletions); notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md (use metrics block deletion; no use makes only a candidate); notes/items/gh-adamtornhill-code-maat.md
- +2 more from lanes b39-b42 (listed without their own line): notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md; notes/items/uber-com-us-en-blog-ai-code-cleanup.md
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune note: cutting tests by coverage overlap would delete safety tests sharing a happy-path test's lines (inferred)
- notes/items/knip-dev-features-production-mode.md: static reachability does not show use: entry points launched dynamically (hooks named in config, scripts spawned by path, extensions listed in a manifest) are invisible, so a raw dead-code run proposes wrong deletions (unmeasured)

## History
- 2026-11-15 b3: created from MemSecBench
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it
- 2026-11-16 b8: refined with the test-audit skill; statement unchanged; cleanup applied to a test suite
- 2026-11-16 b11: refined with Understanding Test Deletion; redundant-test-deletion-lost-coverage and redundant-means-no-unique-kill attached; statement unchanged
- 2026-11-16 b11: reduced-suites-miss-real-failures attached; statement unchanged
- 2026-11-16 b29: refined with the StrykerJS 5 post; statement unchanged
- 2026-11-16 b32: unique-line-coverage-score and sole-run-files-before-deleting (technique) attached from MultiFileTest; statement unchanged
- 2026-11-16 b33: refined with the code-debloating ground-truth study; statement unchanged; cleanup applied to code removal
- 2026-11-16 b33: second line from the code-debloating study (proposal side vs veto side); statement unchanged
- 2026-11-16 b35: read-removal-tradeoffs-before-restore (technique) attached from OpenClaw's test-writing guide; statement unchanged
- 2026-11-16 b35: refined with the test-suite evolution study; passing-deleted-tests-quarter-lost-coverage (evidence+) attached; statement unchanged
- 2026-11-16 b35: coverage-preserving-cuts-lost-kills, random-cuts-lost-quarter-of-kills and cut-suite-kill-loss-stable-later (evidence+), judge-cut-on-later-failures (technique) attached from the test-suite reduction trade-offs paper; statement unchanged
- 2026-11-16 b35: refined with Meta's SCARF post (two counted lines; six glosses shortened for room, content kept); dynamic-use-edges-for-dead-code, deletion-reason-feeds-analysis and block-before-delete (technique), reviewed-auto-deletions-still-slipped (evidence+) attached; statement unchanged
- 2026-11-16 b35: refined with the Code Maat repo (counted line, path only for room); statement unchanged
- 2026-11-16 b39: static-reachability-missed-dynamic-loads (evidence+) attached from the Sentry dead-code talk; statement unchanged
- 2026-11-16 b40: refined with Google's Sensenmann post (counted line, bare path for room: over 1000 reviewed deletion changes a week, no acceptance rate); test-shares-its-librarys-fate, text-search-gate-on-graph-deletions, keep-list-for-unlogged-code and reachability-first-run-counts-tiebreak (technique) attached; statement unchanged
- 2026-11-16 b40: refined with Uber's AutoClean post (counted line, bare path for room: named failures, deleting a test that covered kept behaviour and stopping after inlining without propagating); statement unchanged
- 2026-11-16 b40: report-then-cut-with-build-gate and pickaxe-label-dead-candidates (technique), agent-dead-code-pass-gate-caught-few and grep-dead-export-false-positives (evidence+) attached from the dead-code slash-command post; statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 b50: refined with TestPrune; statement unchanged
- 2026-11-16 b54: kill-set-diff-base-to-tip (technique) attached from Test Double's mutation-testing post; statement unchanged
- 2026-11-16 b61: refined with knip's production mode docs; statement unchanged
- 2026-11-16 b64: removed-memory-panel-left-injection (evidence+) and cut-context-reader-with-writer (technique) attached from the Cursor Memories thread; statement unchanged
- 2026-11-17 b132: guidance-rewrite-dropped-facts (evidence+) attached from the dokimi repository; statement unchanged
