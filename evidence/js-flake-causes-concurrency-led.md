---
name: In JavaScript flaky-test fixes, concurrency narrowly led async wait
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
Of 358 flaky-test commits from popular JavaScript repos, causes were concurrency 74 (20.7%), async wait 70 (19.6%), OS 66 (18.4%), network 45 (12.6%) and platform 37 (10.3%); test-order dependence was rare.

## Sources
- notes/items/arxiv-org-abs-2207-01047.md: labels from commit text, nothing run; Node.js core gave 467 of 735 matched commits; Table III sums to 365
- conflicts with: async-wait-leads-flake-causes

## History
- 2026-11-16 b41: created from the JavaScript flaky-test study
