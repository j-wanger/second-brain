---
name: Tiered context-pressure notices ask for a handoff
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A prompt-submit hook reads context usage and injects a notice at 70%, a warning at 80% and, at 90%, a message to write a handoff now before automatic compaction.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: skill-activation-prompt.ts; the docs say 90% blocks, the code only prints (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
