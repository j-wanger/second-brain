---
name: After each edit, name the docs that describe the edited file
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After each file edit, a hook tells the agent which docs describe that file, once per session per file, read from the same if-X-changes-check-Y map the commit lint uses, so drift is flagged during the work rather than at commit.

## Sources
- sources/repos/avtak__divan.md: scripts/hooks/coupled.py; unmeasured

## History
- 2026-11-17 b115: created from the divan repo study
