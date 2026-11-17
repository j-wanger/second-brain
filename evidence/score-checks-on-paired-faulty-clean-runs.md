---
name: Score a check on paired faulty and clean runs
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run each proposed check on paired faulty and clean runs and score detection minus false alarms, so a check must earn its place on both.

## Sources
- notes/items/arxiv-org-abs-2610-17724.md: the paper's paired fault-injection design; applying it to choose stop checks is the note's proposal

## History
- 2026-11-16 b43: created from the Sauron evidence-first verifier paper
