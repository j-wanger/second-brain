---
name: A task is scored at the end or mid-run, never both
status: dropped
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Define each task's score one way: end scoring of one submission, or intermediate scoring the agent may call mid-run, aggregated over a score log. Forbid defining both, so one signal is the score.

## Sources
- notes/items/gh-metr-task-standard.md: METR Task Standard v0.5.0's two exclusive scoring modes; unmeasured

## History
- 2026-11-16 b22: created from the METR Task Standard
- 2026-11-16 f-b22: dropped (verifier b22, log 2746: allowing a mid-run score log to be the score does not carry out score-final-state); now an Implementations line on score-final-state
