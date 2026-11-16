---
name: Plant real bugs by pinning the release where most later fixes were live
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Pin the release tag where the most later-fixed bugs were still live, and split each later upstream fix into a hidden test patch and a gold patch, giving many real bugs per repository with known fixes.

## Sources
- notes/items/gh-facebookresearch-swe-sweep.md: SWE-sweep's maxbug tag; public history is in training data and nothing detects recall

## History
- 2026-11-16 b21: created from SWE-sweep
