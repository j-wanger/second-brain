---
name: Logic and multiple bugs were much harder to fix than syntax bugs
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On DebugBench (LeetCode, zero-shot), gpt-4-0613 fixed 75.0% and gpt-3.5 62.1% of planted bugs, both below humans; logic and multiple bugs were much harder than syntax and reference bugs.

## Sources
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench Sec. 3; a pooled fix rate hides the split by bug kind

## History
- 2026-11-16 b70: created from DebugBench
