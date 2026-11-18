---
name: "Resume a long run from its append-only results ledger"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Write each task's result to an append-only ledger under its key before moving on; on restart, skip every key that already holds a result (HAL reruns errors), so a long run resumes without redoing kept outcomes.

## Sources
- notes/items/gh-princeton-pli-hal-harness.md: hal/agent_runner.py get_remaining_tasks; not run
- sources/repos/lunaryan__drift-benchmark.md: faithfulness_scorer.py appends scores to JSONL and on restart skips component IDs already scored, so an interrupted judge pass does not re-spend tokens

## History
- 2026-11-16 b69: created from the HAL harness repo
- 2026-11-17 b69: attached the Temporal Python SDK note; statement widened from tasks to steps (created this batch)
- 2026-11-17 f-b69: Temporal Sources line removed and statement returned to tasks (verifier b69, log 10690): the line was the note's plan for its own harness, and Temporal does not resume from a keyed results ledger
