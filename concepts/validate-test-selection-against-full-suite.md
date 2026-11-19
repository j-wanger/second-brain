---
name: A test selector may skip tests only once its misses are measured against the full suite
aliases: [test selection validation, selective testing gate, test impact analysis rollout]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: approximate-toward-the-cheap-error, type: overlaps, why: "shared: a selector that skips work must err toward running tests; differs: this one decides when a selector may skip at all and how its misses are measured"}
  - {to: cost-beside-accuracy, type: overlaps, why: "shared: a saving counts only beside what it misses; differs: this governs which checks run per change, not how agents are compared"}
---
Let a per-change test selector skip tests only where replayed history shows its misses against the full suite are rare and its saving exceeds the selection overhead; keep the full suite running behind it, in CI or after merge.

## Implementations
- notes/items/arxiv-org-abs-1810-05286.md: Facebook lets its predictive selector skip tests at diff and land time because a stabilization stage runs every test on master every few hours and files tickets (unmeasured)

## History
- 2026-11-19 b170: created by the catch-all consolidation of cost-beside-accuracy (review/consolidate/cost-beside-accuracy.json): no idea governed when a per-change selector may skip tests (verifier f-b32, log 4258); admission rechecked; test-selection techniques and findings moved here from cost-beside-accuracy, others also attached
- 2026-11-19 f-b170: verifier b170 (log 22923): removed the worktrunk and Mill Implementations lines, which restated the attached techniques advisory-selection-before-promotion and select-before-merge-revert-after from the same notes; selected-tests-passed-full-suite-failed (evidence+) and run-all-on-a-sample-of-changes (technique) attached
- 2026-11-19 f-b170: verifier b170 (log 22923): Facebook predictive selection Implementations line added so the idea keeps a source line (lint) after the duplicate lines were removed; statement unchanged
