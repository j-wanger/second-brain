---
name: Broad policy relaxations cannot relax critical rules
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
When a pack-wide or default policy relaxes rules to warn or log, keep critical-severity rules blocking; only an explicit per-rule override can relax one, so a global setting cannot switch the guard off by accident.

## Sources
- sources/repos/Dicklesworthstone__destructive_command_guard.md: src/config.rs

## History
- 2026-11-17 b91: created from the destructive_command_guard repository
