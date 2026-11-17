---
name: Resolved patches mostly edited different functions than the gold fix
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Among resolved SWE-bench Verified patches, file-level F1 against gold was 1 for 55-95% of patches but function-level F1 was 1 for only 6-26%, so hidden tests written for the gold fix may not cover what agents changed.

## Sources
- notes/items/arxiv-org-abs-2410-12468.md: Finding 2, 10 agents; the gold patch need not be optimal, and similarity is not quality

## History
- 2026-11-17 b74: created from the SWE-bench Verified patch audit
