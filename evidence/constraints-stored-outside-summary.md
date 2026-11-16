---
name: Constraints kept outside the summary survived compaction
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Compactors kept 17% of side constraints; storing constraints outside the summary and re-appending them lifted retention above 90%.

## Sources
- notes/items/neurips-cc-virtual-2026-176245.md: "Lost in Context Compaction" (arXiv 2608.11242), cited and checked by the note
- notes/items/arxiv-org-abs-2608-11242.md: the paper itself: compactors kept 17% of rules on average, none above 28.6% of real constraints from GitHub issues
- notes/items/arxiv-org-abs-2608-11242.md: a registry re-appended after each summary: retention 90-95%, compliance within 2.2 points of restating the rule, on the authors' explicit, scope-marked rules

## History
- 2026-11-16 b12: created from the instruction-survival compaction study
- 2026-11-16 b42: the primary paper added as a source
- 2026-11-16 b42: the registry result and its limit added from the primary paper
