---
name: "Resume a long run from its append-only results ledger"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Write each task or step's result to an append-only ledger under its key before moving on; on restart, skip every key that already holds a result (HAL reruns errors), so a long run resumes without redoing kept outcomes.

## Sources
- notes/items/gh-princeton-pli-hal-harness.md: hal/agent_runner.py get_remaining_tasks; not run
- notes/items/gh-temporalio-sdk-python.md: the note's proposal: key each expensive step by (generation, candidate, cell, attempt), write its result before moving on, skip keyed results on restart; passes only once a run is lost to a crash

## History
- 2026-11-16 b69: created from the HAL harness repo
- 2026-11-17 b69: attached the Temporal Python SDK note; statement widened from tasks to steps (created this batch)
