---
name: Fusing semantic and structural code rankings raised MRR
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
Reciprocal-rank fusion (k=60) of an embedding retriever's and a repository map's top-20 file lists raised MRR from 0.2296 to 0.2713 and Recall@20 from 0.7070 to 0.7331.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: paper/main.tex; 287 samples, stored rankings only; one task family's MRR stayed below another single retriever; repository-map scores predate a determinism fix

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
