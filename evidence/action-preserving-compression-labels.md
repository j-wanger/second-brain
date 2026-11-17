---
name: Build compression labels from preserved next actions
kind: technique
attached_to:
  - {to: shortened-context-keeps-next-action, as: technique}
---
A teacher writes 8 candidate compressions; the agent samples 8 reference actions on the raw output; candidates whose greedy action scores under 0.6 similarity are dropped and the 4 shortest kept. If none pass, the raw output is the label.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Sec. III-B; src/compression/anchor_reward.py
- sources/repos/TsinghuaISE__CoACT.md: repo config.yaml; anchor actions sampled at temperature 0.7, select_top_k 4, min_similarity 0.6; a synthetic unchanged target when no candidate passes

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
- 2026-11-17 b107: Sources line from the CoACT repo (paper already stored)
