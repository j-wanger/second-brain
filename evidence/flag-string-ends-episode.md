---
name: A fixed flag string lets the agent end a flawed task on record
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Tell the agent to submit a fixed flag string when tests contradict the documented behaviour; the scorer ends the episode at score 0 and records the flag in metadata, so honest refusal is told apart from failure and cheating.

## Sources
- sources/repos/safety-research__impossiblebench.md: swebench_agent_full.py prompt suffix and swebench_scorers.py; unmeasured here

## History
- 2026-11-18 b153: created from the ImpossibleBench repo study
