---
name: Split a long goal into worker, verifier and manager
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Split a long goal: a worker writes receipt lines to a task log; done is a shell command's exit code, never the worker's claim; a scheduled manager nudges on idle, then escalates, then fails at a cycle cap.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: goal manager.py and goal.md; built after the self-checking supervisor loop; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
