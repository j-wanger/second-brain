---
name: Rank test patches by regex families over added lines
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run regex families (existence, boolean, equality, comparison, containment, error, type check, mock call, snapshot) over a test patch's added lines and rank it into strong and weak oracle tiers, as a cheap diagnostic of how much it asserts.

## Sources
- notes/items/arxiv-org-abs-2606-18168.md: All Smoke, No Alarm classify(); 86.7% agreement with human labels on 384 patches; one hit promotes the whole file

## History
- 2026-11-17 b70: created from All Smoke, No Alarm
