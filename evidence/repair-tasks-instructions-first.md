---
name: Repair a broken task with the smallest edit, instructions first
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When fixing a defective benchmark task, change as little as possible: edit the instructions first, the tests only when needed, and the gold patch almost never.

## Sources
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: SWE-Bench Pro Verified (arXiv 2609.08149), read directly; an LLM drafted each fix and humans made the final edits

## History
- 2026-11-16 b25: created from OpenAI's SWE-bench Pro audit note
