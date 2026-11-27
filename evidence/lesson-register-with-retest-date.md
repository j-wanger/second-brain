---
name: "One repository registers each lesson with its model, anchor and retest date"
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
  - {to: exceptions-retire-by-check, as: technique}
---
One repository registers each lesson with its file, anchor text, motivating model, fix type, since date and retest date; a lint check warns when the anchor leaves its file or the retest date passes, prompting review.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: check 18 and the lessons register in the released template
- sources/repos/avtak__divan.md: logs/lessons.csv, lint check 18 and the record skill, which also asks for what the lesson should stop and how to see it

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
