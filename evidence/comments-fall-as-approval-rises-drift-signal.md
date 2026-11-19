---
name: "Falling comments with rising approval as a reviewer drift signal"
kind: technique
attached_to:
  - {to: remeasure-checker-on-change, as: technique}
---
Track each reviewer's approval rate and comments per review over time; comments falling while approval rises signals a reviewer that has stopped inspecting, human or model.

## Sources
- notes/items/arxiv-org-abs-2606-22721.md: the effort proxy from the paper; applying it to model reviewers is the note's inference

## History
- 2026-11-16 b42: created from the reviewer habituation study
- 2026-11-19 b168: moved from independent-verifier to remeasure-checker-on-change (promotion pass): a drift signal for a reviewer over time, not about maker independence
