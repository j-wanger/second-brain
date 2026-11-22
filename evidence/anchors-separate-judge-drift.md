---
name: "Rescored frozen anchors tell judge drift from system drift"
kind: technique
attached_to:
  - {to: remeasure-checker-on-change, as: technique}
---
Keep rescoring frozen labelled anchor items with the current judge. Only judge drift moves the anchors, so an anchor alarm blames the judge, not the system.

## Sources
- notes/items/arxiv-org-abs-2606-15474.md: every fifth position one of k anchors with frozen human labels is rescored by the current judge, and a betting process per rubric alarms on the judge-minus-human gap; the featured setup cost about 0.64 of strong-judging every item
- bound: notes/items/arxiv-org-abs-2606-15474.md: anchors go stale if the rubric's meaning shifts, and pooled anchors miss drift local to one kind of item

## History
- 2026-11-22 b176: demoted from idea anchors-separate-judge-drift: second-source pass: every anchor item comes from one paper; rescoring frozen labelled anchors with the current judge is a way of re-measuring the checker against independent labels, which the parent's claim covers; both verifiers accepted
