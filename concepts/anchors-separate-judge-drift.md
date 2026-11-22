---
name: Rescored frozen anchors tell judge drift from system drift
aliases: [anchor set, judge drift attribution]
kind: process
parent: remeasure-checker-on-change
theme: evaluation
io: {input: a monitored score from a model judge that may change, operation: "rescore a frozen labelled anchor set with the current judge alongside the live items and compare when each alarms", output: "a drop attributed to none, the system or the judge"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: measure-checker-on-a-panel, type: overlaps, why: "shared: a judge is checked on frozen labelled items; differs: that one is limited to a grader that drives learning, this one to monitoring a live score with no learning loop"}
  - {to: record-harness-version, type: supports, why: "a silent judge or model change is an unrecorded version change; anchors detect it when the version record cannot"}
status: dropped
demoted_to: anchors-separate-judge-drift
---
Applied to a score drop while the judge may have changed: keep rescoring frozen labelled anchor items with the current judge. Only judge drift moves the anchors, so an anchor alarm blames the judge, not the system.

## Implementations
- notes/items/arxiv-org-abs-2606-15474.md: every fifth position one of k anchors with frozen human labels is rescored by the current judge, and a betting process per rubric alarms on the judge-minus-human gap; the featured setup cost about 0.64 of strong-judging every item
- bound: notes/items/arxiv-org-abs-2606-15474.md: anchors go stale if the rubric's meaning shifts, and pooled anchors miss drift local to one kind of item

## History
- 2026-11-17 b76: created from the judge-drift attribution paper as a child of judge-grader-on-anchor-not-downstream; it adds attributing a monitored drop to the judge or the system
- 2026-11-17 f-b76: parent moved from judge-grader-on-anchor-not-downstream to measure-checker-on-a-panel (verifier b76, log 11745): the source is production monitoring with no learning loop; overlaps relation kept to the old parent; statement unchanged
- 2026-11-17 f-b76: Implementations line gets the setup's cost from the dropped sampled-strong-judge-cost (verifier b76, log 11750); statement unchanged
- 2026-11-19 f-owner: owner ruling 2026-11-19; verifier b168 (log 22466): parent moved from measure-checker-on-a-panel to remeasure-checker-on-change, the rule whose narrower case it is; overlaps relation to the old parent kept; statement unchanged
- 2026-11-22 b176: demoted to technique anchors-separate-judge-drift on remeasure-checker-on-change: second-source pass: every anchor item comes from one paper; rescoring frozen labelled anchors with the current judge is a way of re-measuring the checker against independent labels, which the parent's claim covers; both verifiers accepted
