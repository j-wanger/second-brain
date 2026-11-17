---
name: The executor marks a phase done; only a named reviewer marks it accepted
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
Keep a run as ordered phases: the executor may mark one done, but only a named reviewer's verdict marks it accepted. Resume walks to the first unaccepted phase, re-checking work finished before review after a crash or compaction.

## Sources
- notes/items/gh-wanshuiyin-auto-claude-code-research-in-sleep.md: tools/run_state.py; unmeasured

## History
- 2026-11-16 b47: created from the ARIS auto-research study
