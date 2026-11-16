---
name: Removing leaked and weak-test passes halved resolution rates
aliases: [Lite and Verified audit]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: freeze-memory-before-scoring, as: evidence+}
---
About 33% of passes leaked the solution on two curated benchmark subsets too, since curation targeted weak tests and vague issues, not leakage. Filtering suspicious passes cut resolution from 18% to 9.33% and from 22.4% to 10.0%.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Section 2.3; judged by hand against the gold patch; late-2024 models; inconsistent numbers in the paper

## History
- 2026-11-16 b9: created from SWE-Bench+
