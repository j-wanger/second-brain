---
name: Score a weak model's partial trajectory to continue or escalate
kind: technique
attached_to:
  - {to: route-on-early-turn-evidence, as: technique}
---
Run the weak model K turns (1 to 4). If it submits, return its patch; otherwise a LoRA value head scores the partial trajectory and one tuned threshold decides: continue, or restart the strong model from the original prompt.

## Sources
- notes/items/arxiv-org-abs-2607-00053.md: SWE-Router Algorithm 1; Qwen2.5-Coder-7B head trained on resolved labels

## History
- 2026-11-17 b75: created from SWE-Router
