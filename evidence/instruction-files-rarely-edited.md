---
status: dropped
dropped_why: "verifier b81, log 12353: edit and author counts say nothing about review discussion; 'one author means little second look' was the resolver's inference"
name: Instruction files are rarely edited, mostly by one author
kind: finding
attached_to:
  - {to: review-instruction-file-edits, as: evidence+}
---
The median agent instruction file has two recorded edits and one author, and 40.4% have only one edit.

## Sources
- notes/items/arxiv-org-abs-2611-02383.md: RQ3, 5,396 heading edit events from the AIDev PR dataset

## History
- 2026-11-17 b81: created from the agent instruction-file template study
- 2026-11-17 f-b81: dropped (verifier b81, log 12353: edit and author counts say nothing about review discussion; 'one author means little second look' was the resolver's inference)
