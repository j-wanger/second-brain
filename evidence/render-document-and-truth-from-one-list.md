---
name: Render each test document and its ground truth from one list
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Generate synthetic test documents and their ground-truth JSON from one canonical list so they always agree; the real pipeline records which stage produced each parse, and a scorer compares rows by position.

## Sources
- sources/repos/AlexITC__expense-tracker.md: tools/README.md and tools/score.py; seeded, no personal data; descriptions scored by word inclusion

## History
- 2026-11-17 b87: created from the expense-tracker repo note
