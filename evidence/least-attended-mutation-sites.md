---
name: "Plant bugs where a model attends least"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Average a model's self-attention over heads and layers, take the 10% least-attended tokens, and plant bugs in the 10% of statements holding the most such tokens, so the bugs are hard for that model.

## Sources
- notes/items/arxiv-org-abs-2310-02407.md: Algorithm 1, attention_analyzer.py; hardness is relative to the attending model, and string-matching tokens inflates statements with common tokens (inferred from code)

## History
- 2026-11-17 b69: created from BugFarm
