---
name: Label a stop monitor's training windows from the final verdict alone
kind: technique
attached_to:
  - {to: judge-run-monitors-within-task, as: technique}
---
Train a cheap failure monitor without step annotation: every window of a failed run is ABORT; on a passed run the last two steps are DELIVER and earlier ones CONTINUE. Show it only the last three action and observation pairs.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: stoploss/windows.py; 61,315 windows from 4,867 tasks, LoRA on 7-8B models

## History
- 2026-11-16 b67: created from StopLoss
