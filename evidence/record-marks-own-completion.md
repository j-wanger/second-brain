---
name: A run record marks its own completion
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Count a task as done only when its record holds an exit status; read completion from the record itself, so an empty, unparseable or statusless record shows an unfinished run.

## Sources
- notes/items/swe-agent-com-latest-usage-trajectories.md: should_skip() in run_batch.py; it then deletes such records silently and reruns, which loses crash evidence

## History
- 2026-11-16 b25: created from SWE-agent trajectories
