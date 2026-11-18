---
name: Flag defensive-code patterns only past a per-file count
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Flag defensive-code slop with syntax-tree rules, such as a function body running 3 or more isinstance-raise checks, None-return guards or try/except blocks, and report a rule only when it hits its minimum count in a file.

## Sources
- sources/repos/gabeorlanski__scb-check.md: resources/slop_rules/defensive.yaml and pipeline.py thresholds; unmeasured

## History
- 2026-11-17 b126: created from the scb-check repo study
