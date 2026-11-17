---
name: Randomize per task and use the person's own time forecast as a covariate
kind: technique
attached_to:
  - {to: measure-tool-benefit-not-perceived, as: technique}
---
Randomize the tool per task, so each person is their own control; before the flip, have them forecast the time without the tool, and regress log time on the treatment flag with the log forecast as a difficulty covariate.

## Sources
- notes/items/arxiv-org-abs-2507-09089.md: METR RCT, Sec 2.2-2.3 and App D.1

## History
- 2026-11-16 b62: created, from METR's developer RCT
