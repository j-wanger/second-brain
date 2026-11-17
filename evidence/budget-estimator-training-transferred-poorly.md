---
name: A trained budget estimator learned its task but transferred poorly
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
Fine-tuning a 7B model as a budget estimator lifted feasibility accuracy from 25.5% to about 90%, but interval coverage topped out at 47%, RL alone collapsed into calling everything impossible, and cross-task transfer kept 17-36% of reward.

## Sources
- notes/items/arxiv-org-abs-2606-00198.md: Qwen2.5-7B, SFT on 794 Sokoban samples then GRPO

## History
- 2026-11-16 b67: created from BAGEN
