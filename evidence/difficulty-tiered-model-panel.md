---
name: Tier the model call by estimated difficulty, with a high-stakes override
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Below a budget threshold of estimated difficulty, send the query to the cheapest single model; between thresholds, to a cheap panel whose answers are fused; above, to the full quality panel. A high-stakes flag forces the full panel.

## Sources
- sources/repos/ulab-uiuc__LLMRouter.md: custom_routers/fusion_gate/gate.py and README.md; read, not run

## History
- 2026-11-18 b161: created from the LLMRouter repo note
