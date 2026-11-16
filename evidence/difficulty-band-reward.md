---
name: Reward a generated task only inside a solve-rate band
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
For each generated bug, take the solve rate over several repair attempts; score the generator 1 when it lies between 0.25 and 0.75 and negative when every attempt or none succeeds, since those carry no signal.

## Sources
- notes/items/arxiv-org-abs-2607-03523.md: Anchored Self-Play Sec. 4.2; the shell launcher's values, not the Python defaults

## History
- 2026-11-16 b26: created from Anchored Self-Play
