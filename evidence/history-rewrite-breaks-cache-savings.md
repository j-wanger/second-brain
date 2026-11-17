---
name: Rewriting history cut tokens but not cost
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
History-rewriting methods (sliding window, AgentDiet) cut tokens about 40% but cut cost only 8.6% or raised it 10.6%, because they break the prefix cache.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Tables I-V; uncached tokens cost about 10x more

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
