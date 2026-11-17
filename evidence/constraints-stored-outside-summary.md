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
- sources/repos/ZhiqiEliWang__compaction-integrity.md: project page: 17% average retention, GPT-5.4-mini 6.7% to 98.0% by dataset and prompt, most compactors lowering compliance; extractor registry retention 93.7%, 95.1% and 90.3% at 0.03 to 12.93 s per 100K-token context

## History
- 2026-11-16 b12: created from the instruction-survival compaction study
- 2026-11-16 b42: the primary paper added as a source
- 2026-11-16 b42: the registry result and its limit added from the primary paper
- 2026-11-17 b109: Sources line from the compaction-integrity repo study
