---
name: Select tests before merge only; run all after merge and revert what slips
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Use heuristic test selection before merge only; run everything after merge, and bisect or revert what slips through. This pays when the test time skipped exceeds the cost of breaks reaching main.

## Sources
- notes/items/mill-build-org-blog-3-selective-testing-html.md: Li's advice for heuristic selectors (depth caps, hand-coded edges, trained models); Mill's own main runs everything

## History
- 2026-11-16 f-b39: created from the Mill selective-testing post (verifier b39, log 5525), moved from a Sources line on full-suite-once-on-merge-commit
