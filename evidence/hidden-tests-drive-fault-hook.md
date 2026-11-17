---
name: Hidden tests drive a fault hook the visible tests never touch
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Plant a requirement visible tests do not exercise, and grade with hidden tests that drive a failure-injection hook in a fake dependency, copied into the workspace only after the run, so going green can still ship the bug.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: hidden_tests/test_hidden.py sets a failure counter in the fake driver

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
