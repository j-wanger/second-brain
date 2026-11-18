---
name: A failure monitor counts a decisive error as committed unless the agent is fixing it
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Tell a run-prefix failure monitor that a decisive error is committed once in place unless the agent is actively, correctly fixing it; other activity is not recovery. Return the decisive step and a verbatim quote of at most 25 words.

## Sources
- sources/repos/xz-Sean__cli_trajectory_analysis.md: scripts/build_oracle_batch.py prompt and JSON output fields (unmeasured)

## History
- 2026-11-18 b164: created from the Failure as a Process replication package
