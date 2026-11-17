---
name: Two AI reviewers tied on F1 with opposite profiles
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On 50 replayed bug-fix PRs with 122 labelled bugs, one AI reviewer had recall 0.69 and precision 0.30 (F1 0.42), another 0.36 and 0.47 (F1 0.41); others ranged from recall 0.03 to 0.36.

## Sources
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: vendor ranks its own reviewer first; one review per tool per PR, no repeats; ground truth and judge prompts unpublished

## History
- 2026-11-16 b48: created from Tenki's per-bug reviewer benchmark
