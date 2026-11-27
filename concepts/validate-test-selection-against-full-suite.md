---
name: A test selector is verified against the broader checks it skips
aliases: [test selection validation, selective testing gate, test impact analysis rollout]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: approximate-toward-the-cheap-error, type: overlaps, why: "shared: a selector that skips work must account for its misses; differs: this one decides when a selector may be relied on and how its misses are assessed against broader checks"}
  - {to: cost-beside-accuracy, type: overlaps, why: "shared: a saving counts only beside what it misses; differs: this governs which checks run per change, not how agents are compared"}
---
Rely on a test selector only after assessing its misses against broader checks, with replay where suitable and full costs counted. Keep broader verification and a suitable fallback, timed to preserve required gates.

## Implementations
- notes/items/arxiv-org-abs-1810-05286.md: Facebook lets its predictive selector skip tests at diff and land time because a stabilization stage runs every test on master every few hours and files tickets (unmeasured)

## History
- 2026-11-19 b170: created by the catch-all consolidation of cost-beside-accuracy (review/consolidate/cost-beside-accuracy.json): no idea governed when a per-change selector may skip tests (verifier f-b32, log 4258); admission rechecked; test-selection techniques and findings moved here from cost-beside-accuracy, others also attached
- 2026-11-19 f-b170: verifier b170 (log 22923): removed the worktrunk and Mill Implementations lines, which restated the attached techniques advisory-selection-before-promotion and select-before-merge-revert-after from the same notes; selected-tests-passed-full-suite-failed (evidence+) and run-all-on-a-sample-of-changes (technique) attached
- 2026-11-19 f-b170: verifier b170 (log 22923): Facebook predictive selection Implementations line added so the idea keeps a source line (lint) after the duplicate lines were removed; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/9 (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md); reviewer-accepted wording (review/verification-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/9 (review/verification-9-metadata-2026-11-26.json): relation why (to approximate-toward-the-cheap-error)
