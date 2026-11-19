---
name: An embedding rerank rescued text search but added nothing to structural search
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: mixed}
---
On structural code-retrieval fixtures, ast-grep reached recall 1.00 with 81.7% token savings against rg's 0.50 and 37.6%; an embedding rerank lifted rg's recall to 1.00 but left ast-grep's results unchanged.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: retrieval quality only, no task success or agent loop; offline Python, Go and TS fixtures, top-K 3; the rerank over ast-grep only added an embedding round-trip of latency

## History
- 2026-11-17 b102: created from the PointFive context-optimization benchmark; supports a second signal rescuing a weak one, limits it where the first already finds every target
- 2026-11-18 x: attached both for and against hybrid-retrieval; now one mixed attachment (owner ruling: mixed type)
