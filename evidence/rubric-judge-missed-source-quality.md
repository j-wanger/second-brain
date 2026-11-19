---
name: A rubric model judge missed problems humans caught, such as content-farm sources
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A single model-judge call scoring a research rubric missed problems human testers caught, such as the agent preferring content-farm sources.

## Sources
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: rubric of factual accuracy, citation accuracy, completeness, source quality and tool efficiency; no counts given

## History
- 2026-11-16 b41: created from Anthropic's multi-agent research system post
- 2026-11-19 b169: moved from check-the-scoring-instrument to independent-verifier (consolidation): a model judge passed work human testers rejected, measuring the checker by the wrong work it passes; not a silent code defect
