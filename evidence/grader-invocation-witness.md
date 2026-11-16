---
name: Prove the grader's real decision line ran
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Patch the grader and attribute each call by caller frame, so only calls from its real decision line count; this proves the scoring path ran, not that it judged well.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/invocation_witness.py, sentinel.py, witnessed.py

## History
- 2026-11-16 b27: created from evalmut
