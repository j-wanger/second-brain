---
name: Find failure patterns by clustering per-facet trace summaries
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Find failure and intent patterns by clustering: a model writes one short summary per facet (intent, outcome, issues) per trace, summaries are embedded and clustered, and new traces join a cluster by centroid and learned radius.

## Sources
- sources/repos/langfuse__langfuse.md: specs/langfuse-topics-bedrock-embedding-research.md and topics/models.ts, cosine UMAP then HDBSCAN (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; automates the grouping step of error analysis
