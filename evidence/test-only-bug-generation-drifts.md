---
name: Bugs generated against tests alone drifted away from real bugs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
Tests confirm a generated bug is valid, not realistic: self-play rewarded only by tests drifted toward hard but odd bugs, hurt repair on one model's real wrong outputs, and gains on one bug source were flat or negative on another.

## Sources
- notes/items/arxiv-org-abs-2607-03523.md: Anchored Self-Play, Table 1b; Qwen2.5-Coder-7B, Python function-level tasks only

## History
- 2026-11-16 b26: created from Anchored Self-Play
