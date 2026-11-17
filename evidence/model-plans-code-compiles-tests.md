---
name: The model writes a test plan; code compiles it into a test
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Have the model write a JSON plan of actors, steps and checks, and let a deterministic compiler turn it into a self-contained test file, rather than having the model write test code.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: agent/planner.py and agent/compiler.py (D-21)

## History
- 2026-11-16 b57: created from requirements-as-the-oracle
