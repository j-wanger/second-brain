---
name: Agent-navigated skill pack beat a retrieve-and-rerank pipeline
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
On long-document QA, a hybrid retrieve-and-rerank baseline that fed evidence chunks straight to the model trailed an agent navigating a flat skill pack over the same chunks in most cells.

## Sources
- notes/items/arxiv-org-abs-2607-17598.md: Appendix A.3 baseline against the flat condition

## History
- 2026-11-16 b63: created from the progressive-disclosure paper
