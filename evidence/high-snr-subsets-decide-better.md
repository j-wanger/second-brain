---
name: Keeping high signal-to-noise subtasks improved decisions
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
A 16-subtask slice of MMLU chosen by signal-to-noise had higher ratio than the full set and 2.6 points better decision accuracy; AutoBencher gained 5 points with 6 subtasks.

## Sources
- notes/items/arxiv-org-abs-2508-13144.md: section 5.1, subtasks ranked by ratio and added greedily; averaging the last k checkpoints gave small but consistent gains, often well under 1 point

## History
- 2026-11-16 b16: created from Signal and Noise
