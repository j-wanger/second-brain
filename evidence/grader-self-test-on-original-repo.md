---
name: A frozen choice grader must label the original repo correctly
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Grade convention choices with a tokenizer and regex presets over net-added diff lines, freeze the rule before the first run, and require a self-test: the original repo, read as all new, must grade as following the code.

## Sources
- notes/items/arxiv-org-abs-2610-30571.md: scripts/judge.py

## History
- 2026-11-16 b52: created from the stale instruction files paper
