---
name: A same-model companion checking every two steps had no effect
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
A companion that had the same model read the agent's last 3 steps every 2 steps and inject guidance had no effect across six tasks: mean d=+0.047 on score and +0.014 on repetition; baseline won 3 of 6 tasks.

## Sources
- notes/items/arxiv-org-abs-2604-13759.md: Cognitive Companion, Table 6; 6 steps per run, 3 runs per condition, quality judged by the same model

## History
- 2026-11-17 b74: created from the Cognitive Companion paper
