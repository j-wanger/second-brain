---
name: Training cut compaction summaries missing state or next action
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
---
After training, compaction summaries missing state fell from 3.1% to 0.2%, and those missing the next action from 8.2% to 2.2%.

## Sources
- notes/items/arxiv-org-abs-2610-02163.md: Section 3.3; keyword screening plus spot checks

## History
- 2026-11-16 b65: created from the AutoCompact paper
