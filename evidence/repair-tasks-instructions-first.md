---
name: Repair a broken task with the smallest edit, instructions first
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
When fixing a defective benchmark task, change as little as possible: edit the instructions first, the tests only when needed, and the gold patch almost never.

## Sources
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: SWE-Bench Pro Verified (arXiv 2609.08149), read directly; an LLM drafted each fix and humans made the final edits

## History
- 2026-11-16 b25: created from OpenAI's SWE-bench Pro audit note
- 2026-11-16 b29: Sources line from the Terminal Bench 4 audit post; statement unchanged
- 2026-11-16 f-b29: Terminal Bench 4 Sources line removed (verifier b29, log 3731): the port rewrote graders, so it does not support changing as little as possible; the stated-limits fix now sits on terminal-bench-tasks-mostly-flawed
- 2026-11-19 b170: moved from measure-checker-on-a-panel to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: how a mismatched task is repaired
