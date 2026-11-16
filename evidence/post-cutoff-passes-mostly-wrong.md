---
name: On a post-cutoff rebuilt set most passing patches were still wrong
aliases: [SWE-Bench+ Table 3]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On a benchmark rebuilt from issues after the models' cutoffs, about 67.72% of passing patches were still judged not truly correct; most changed the wrong file or function and still passed the tests.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Section 4; judged by humans against the gold patch, so valid alternatives depend on reviewer judgment

## History
- 2026-11-16 b9: created from SWE-Bench+
