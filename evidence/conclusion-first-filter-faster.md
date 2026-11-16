---
name: A fine-tuned filter deciding first was faster and more precise
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
For a fine-tuned comment filter on 400 cases, conclusion-first output gave 77.1% precision at 1.7 s, reasoning-first 65.8% at 31 s, and bare yes/no 63.3%.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR Table 3; a fine-tuned binary classifier trained on that shape, which may not hold for a prompted reviewer

## History
- 2026-11-16 b32: created from BitsAI-CR
