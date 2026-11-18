---
name: A top-score threshold was not a reliable signal to abstain
kind: finding
attached_to:
  - {to: abstain-when-unsupported, as: evidence-}
---
A frozen lexical score threshold raised selective success@20 on the natural split only from 0.461 to 0.496; a BM25 threshold passed only 0.214 of positives and cut it from 0.429 to 0.290.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: paper/main.tex; 82 no-gold samples reused across splits, a prevalence-transfer diagnostic; the README's repo-grouped cross-validation over 50 natural no-gold cases found no improvement at all
- conflicts with: pooled-controls-inflate-abstention

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
