---
name: Run a deliberately broken scorer through the same path; publish nothing if it discriminates
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run a deliberately broken scorer through the same grading path; it must fail to tell clean from defective. If it is missing, never invoked, or discriminates, publish nothing.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/negative_control.py

## History
- 2026-11-16 b27: created from evalmut
