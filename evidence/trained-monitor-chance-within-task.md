---
name: A fine-tuned run monitor was at chance within task
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
  - {to: spend-before-the-run, as: evidence+}
---
A LoRA-tuned neural monitor gave within-task AUC 0.50 [0.48, 0.51] at 20k tokens over 32,406 attempts, and stayed near 0.50 in easy, medium and hard tiers.

## Sources
- notes/items/arxiv-org-abs-2610-35971.md: Table III; later-landmark AUC values unverified by the note

## History
- 2026-11-16 b10: created from the continue-or-restart paper
