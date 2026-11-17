---
name: Build compression labels from preserved next actions
kind: technique
attached_to:
  - {to: shortened-context-keeps-next-action, as: technique}
---
A teacher writes 8 candidate compressions; the agent samples 8 reference actions on the raw output; candidates whose greedy action scores under 0.6 similarity are dropped and the 4 shortest kept. If none pass, the raw output is the label.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Sec. III-B; src/compression/anchor_reward.py

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
