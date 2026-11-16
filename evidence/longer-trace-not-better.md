---
name: Across models, longer reasoning did not mean higher accuracy
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Across reasoning models on code tasks, a longer trace did not mean higher accuracy: a 70B distill spent about 1,450 thinking tokens and scored below Qwen3 with reasoning off.

## Sources
- notes/items/arxiv-org-abs-2610-36952.md: Section 4.1; observational across models, only the Qwen3 on/off pair is causal

## History
- 2026-11-16 b10: created from the reasoning-cost study
