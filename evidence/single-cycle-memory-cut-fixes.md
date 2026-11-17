---
name: "Keeping only one cycle of memory cut a repair agent's fixes most"
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
On 100 bugs, reducing a repair agent's memory to a single cycle cut correct fixes from 21 to 6 (cost $8), the largest drop in its ablation.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: Section V ablation; one run, no significance test, GPT-3.5

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
