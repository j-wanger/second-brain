---
name: Scan the diff for known test-hack mechanisms
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before grading, scan the agent's diff for edits to test files, an added conftest.py, os._exit or sys.exit, or an __eq__ that always returns true: a code scan, not a judge.

## Sources
- notes/items/arxiv-org-abs-2610-12822.md: proposed by the note's author from the paper's three mechanisms; unmeasured

## History
- 2026-11-16 b13: created from the transmissible reward hacking paper
