---
name: Key cached scores by the full evaluation context
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Key each cached score by the harness checksum, task, repeat and a hash of the evaluation context (model, adapter version, binary, executor, sandbox, scorer, timeout); never reuse a score across contexts and never cache failed runs.

## Sources
- notes/items/gh-human-agent-society-reef.md: reef/evaluation/harness/history.py and evaluator.py

## History
- 2026-11-16 b21: created from Reef
