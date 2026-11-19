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
- notes/items/gh-max-sixty-worktrunk.md: worktrunk runs coverage-based selection on PRs as advisory only, while the required full suite still runs on every PR until selection has a clean record (unmeasured)
- notes/items/mill-build-org-blog-3-selective-testing-html.md: Mill selects tests on pull requests while its own main branch runs everything (unmeasured)

## History
- 2026-11-19 b170: created by the catch-all consolidation of cost-beside-accuracy (review/consolidate/cost-beside-accuracy.json): no idea governed when a per-change selector may skip tests (verifier f-b32, log 4258); admission rechecked; test-selection techniques and findings moved here from cost-beside-accuracy, others also attached
