---
name: Score a reply cut at the output cap as empty
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a model reply is cut at the output cap, count it as empty rather than salvaging a partial answer from it.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: crbench/runner.py

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
