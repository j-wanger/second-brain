---
name: A timed-out command returns its partial output under a timeout line
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Give each shell command a default timeout (30 s) the agent may raise up to a cap (3600 s); on timeout return the partial output under a line saying the command timed out after that many seconds.

## Sources
- sources/repos/microsoft__debug-gym.md: debug_gym/gym/tools/bash.py and terminals/docker.py (unmeasured)

## History
- 2026-11-18 b141: created from the debug-gym repo study
