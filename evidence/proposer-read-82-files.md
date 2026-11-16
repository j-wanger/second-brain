---
name: A harness proposer read mostly source and traces, not scores
kind: finding
attached_to:
  - {to: mutation-reads-the-population, as: evidence+}
---
Given every prior candidate as files, the proposer read a median of 82 files per iteration (41% source, 40% traces, 6% scores), using about 10 MTok of context per iteration.

## Sources
- notes/items/gh-stanford-iris-lab-meta-harness.md: Meta-Harness paper figures as summarised by the note; the paper reports no dollar cost

## History
- 2026-11-16 b32: created from the Meta-Harness repo
