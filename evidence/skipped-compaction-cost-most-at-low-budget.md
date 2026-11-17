---
name: Skipping learned compaction cost most at a small budget
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
The same trained checkpoint with its compaction calls skipped lost 19.9 points at a $0.10 budget and 1.9 points at $4.00.

## Sources
- notes/items/arxiv-org-abs-2610-02163.md: Section 3.3; the model was trained to expect compaction, which may overstate its value (inferred by the note)

## History
- 2026-11-16 b65: created from the AutoCompact paper
