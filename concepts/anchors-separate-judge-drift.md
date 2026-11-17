---
name: Rescored frozen anchors tell judge drift from system drift
aliases: [anchor set, judge drift attribution]
kind: process
parent: judge-grader-on-anchor-not-downstream
io: {input: a monitored score from a model judge that may change, operation: "rescore a frozen labelled anchor set with the current judge alongside the live items and compare when each alarms", output: "a drop attributed to none, the system or the judge"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: record-harness-version, type: supports, why: "a silent judge or model change is an unrecorded version change; anchors detect it when the version record cannot"}
---
Applied to a score drop while the judge may have changed: keep rescoring frozen labelled anchor items with the current judge. Only judge drift moves the anchors, so an anchor alarm blames the judge, not the system.

## Implementations
- notes/items/arxiv-org-abs-2606-15474.md: every fifth position one of k anchors with frozen human labels is rescored by the current judge, and a betting process per rubric alarms on the judge-minus-human gap
- bound: notes/items/arxiv-org-abs-2606-15474.md: anchors go stale if the rubric's meaning shifts, and pooled anchors miss drift local to one kind of item

## History
- 2026-11-17 b76: created from the judge-drift attribution paper as a child of judge-grader-on-anchor-not-downstream; it adds attributing a monitored drop to the judge or the system
