---
name: What agents read and what they kept differed by model
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
Claude Sonnet 4.5 scored the highest retrieval efficiency (0.658) but also the highest redundancy (0.708); Gemini 2.5 Pro and Devstral 2 showed the largest drop between context read and context kept.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench usage-drop and trajectory metrics

## History
- 2026-11-17 b80: created from ContextBench
