---
name: Show each child edit a different random half of the failures
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
When expanding a candidate into several children, give each child a different random half of the failing tests; it writes one diagnosis, then a rewrite from it, so siblings explore different fixes.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: section 3.3, expansion.py; the ablation credits it with a smaller gain than callee-first ordering
- sources/repos/ccsnow127__SpecForge.md: repo expansion.py takes ceil(n/2) of the failing tests per child, width 3; prompts/diagnosis.txt states a hypothesis, prescription.txt rewrites with it as the priority fix

## History
- 2026-11-16 b56: created from SpecForge
- 2026-11-17 b118: Sources line from the SpecForge repo (diagnosis and prescription prompts, random-half split); statement unchanged
