---
name: "A retriever's version gain showed on its dev half but not on held-out"
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Between two versions of an LLM-reranked code retriever, MRR rose on the dev half (0.4072 to 0.4418) but stayed flat on the held-out half (0.3687 to 0.3703), which had been seen during development as a regression check.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: community submission, mean of three runs per version; hash-based split of 345 samples; the reranker version also changed

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 18 (measurement lens)
