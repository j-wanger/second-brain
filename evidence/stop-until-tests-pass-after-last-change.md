---
name: Block the stop while the last test run failed or files changed since it passed
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook blocks the agent from finishing, once per reply, when the last recorded test run failed or files changed after the last passing run, naming the failure or the changed files. A guard error allows the stop.

## Sources
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: skills/claim-check/scripts/stop_hook.py; failing open is chosen so a guard bug never traps a session; unmeasured

## History
- 2026-11-17 b103: created from the best-of-Agent-Harnesses repo study
