---
name: In one project's CI, queue cost nothing and one job set the pace
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
In about a dozen runs of one project's CI, queue was 2 to 7 s per job (one 306 s outlier); one slowest job set run time; one shard tested 492 to 704 s, others 253 to 360 s.

## Sources
- notes/items/gh-kesin11-actions-timeline.md: measured with the jobs API and jq; splitting the slow job is inferred, not tried

## History
- 2026-11-16 b46: created from actions-timeline
