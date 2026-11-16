---
name: "Compaction prompt fixes kept under 40% of side rules"
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
A compaction prompt with a dedicated constraints slot kept 24-38% of side rules on tool-use histories against 9-24% for a generic prompt; adding one 'preserve constraints' line raised retention to 25-38%, still under 40%.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: retention judged by a model judge checked on 50 human labels; 100K-token histories
- conflicts with: compaction-dropped-constraint-text
- notes/items/arxiv-org-abs-2608-11242.md: rules stated later in the history survived better; strict wording and repetition helped only a little

## History
- 2026-11-16 b42: created from the side-constraint compaction paper; conflicts with compaction-dropped-constraint-text, where a keep-verbatim prompt kept most constraints
- 2026-11-16 b42: position and wording observations from the same source added
