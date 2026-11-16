---
name: Zero a task that breaks a test that passed before
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Before grading, revert any test files the patch touched; then zero the task if any test from the stored list of base passes no longer passes, and report the score without the gate beside it.

## Sources
- notes/items/gh-facebookresearch-swe-sweep.md: tests/shared/swesweep_grade.py and scoring.py

## History
- 2026-11-16 b21: created from SWE-sweep
