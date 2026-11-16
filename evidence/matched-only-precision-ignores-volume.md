---
name: Precision over matched outputs only lets volume rise free
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A review benchmark's grounded precision divides matched true positives by matched candidates only, so unmatched findings cost nothing and a system can add volume without penalty. Report volume beside such a precision.

## Sources
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench scorer computeMetrics, read in code; no run

## History
- 2026-11-16 b29: created from the ReviewBench post
