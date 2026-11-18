---
name: An audit finding that vanishes from a later report stays open
kind: technique
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: technique}
---
Record audit findings as append-only obligations; a finding missing from a later report never closes on its own but is marked an unresolved disappearance, since a model told to clear a flag learns to reword rather than fix.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: tools/forensics_gate.py; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; a vanished finding is not a fixed one
