---
name: Clear stale outputs before a rerun and save the record on crash
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Before rerunning a task, delete its old record and prediction line, and save the new record in a finally block, so a crash leaves a record with its traceback and never a mix of old and new results.

## Sources
- notes/items/swe-agent-com-latest-usage-trajectories.md: mini-swe-agent run/benchmarks/swebench.py; unmeasured

## History
- 2026-11-16 b25: created from SWE-agent trajectories
