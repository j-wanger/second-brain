---
name: Markdown-fenced answers were scored as logic failures
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
Of 33 failed solo drafts, 18 had code wrapped in Markdown fences and all 18 failed; reviewed arms had no fenced finals, so much of the review gain may be format repair (solo upper bound 87.1%).

## Sources
- notes/items/arxiv-org-abs-2607-21656.md: the note's read of the frozen records; 87.1% is an upper bound, the evaluator was not rerun

## History
- 2026-11-17 b84: created from the cross-model code review paper
- 2026-11-19 b169: also attached to ablation-ladder (consolidation), kept on check-the-scoring-instrument: part of the reported review gain may be format repair, not the review feature named
