---
name: Move an agent's recurring calls to fine-tuned small models
kind: technique
attached_to:
  - {to: small-model-for-narrow-helpers, as: technique}
---
Log every non-human model call, curate 10k-100k examples, cluster the prompts into recurring tasks, pick candidate small models, fine-tune each with LoRA or distil from the large model, and retrain periodically.

## Sources
- notes/items/arxiv-org-abs-2506-02153.md: Belcak et al. S1-S6, a position paper with no experiment; the router model is named but not described

## History
- 2026-11-17 b76: created from Small Language Models are the Future of Agentic AI
