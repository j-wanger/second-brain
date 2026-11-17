---
name: Memory learning gave similar results across judge accuracies
kind: finding
attached_to:
  - {to: judge-grader-on-anchor-not-downstream, as: evidence+}
---
In an agent memory that labels runs with a model judge, simulated judges of 70-90% accuracy gave similar task results; ground-truth labels did best. Downstream results barely separate judges of different quality.

## Sources
- notes/items/gh-google-research-reasoning-bank.md: ReasoningBank paper as read by the note; the real judge agreed with ground truth 72.7% on Shopping

## History
- 2026-11-16 b60: created from the ReasoningBank repo study
