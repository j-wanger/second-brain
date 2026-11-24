---
name: "Seven static code retrievers jointly missed few samples"
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
Only 22 of 287 code-retrieval samples were missed at top 20 by every one of seven static retrievers (3 of 101 on trace-to-code): their hits were largely complementary.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: paper draft; the union over seven baselines is an oracle choice, not a deployable method

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 16 (measurement lens)
