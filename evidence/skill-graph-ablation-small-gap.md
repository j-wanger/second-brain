---
name: Removing the skill graph or consolidation cost a few F1 points
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In GSE's ablation, removing the skill relation graph or the consolidation step each dropped test-generation F1 from 0.31 to 0.27; evolution cost about 400K tokens per case, and execution tokens rose about 21%.

## Sources
- notes/items/arxiv-org-abs-2608-06153.md: ablations; about 12 held-out cases per fold, one run, so the gap may be noise (the note's inference)

## History
- 2026-11-16 b56: created from GSE
