---
name: The model writes exact snippet pairs; code builds and applies the diff
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Have the model write each edit as an original snippet matching a continuous block of the file exactly, plus its patched version; code turns them into a diff, and the model retries up to 3 times until it applies.

## Sources
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: app/agents/agent_write_patch.py (unmeasured)

## History
- 2026-11-17 b88: created from the AutoCodeRover repo copy
