---
name: A memory paper's answer gain did not reproduce from its released code
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
A 20-case run of a memory paper's released code got 9/20 correct with the full method, 10/20 ablated and 10/20 with raw dialogue, against the paper's 74.81% vs 52.62%; the released runner built memory with access to the test query.

## Sources
- sources/repos/garrytan__gbrain.md: docs/research/t-mem-2026-09-24/results.md; 20 cases over nine conversations, one judgment each, judge errors visible; not a replication of the paper's table

## History
- 2026-11-17 b126: created from the gbrain repo study
