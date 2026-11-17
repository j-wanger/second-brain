---
name: Mixed agent training data beat one in-domain dataset
kind: finding
attached_to:
  - {to: mix-agent-training-data, as: evidence+}
---
Fine-tuning an 8B model on mixed agent datasets scored 16.6% on SWE-bench against 11.0% when trained on one in-domain dataset.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: Table 6, Qwen3-8B

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
