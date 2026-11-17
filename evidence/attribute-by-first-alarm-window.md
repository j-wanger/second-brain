---
name: Blame the judge when anchors alarm within a window of the main alarm
kind: technique
attached_to:
  - {to: anchors-separate-judge-drift, as: technique}
---
Compare first alarm times: if the anchor monitor fires within a guard window W of the main alarm, the verdict is judge; if the main fires more than W earlier, system. Report "both" as judge.

## Sources
- notes/items/arxiv-org-abs-2606-15474.md: Section 4.4; Proposition 3 says misattribution falls as W, anchor rate and anchor count rise

## History
- 2026-11-17 b76: created from the judge-drift attribution paper
