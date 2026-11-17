---
name: Flag dead runs from their transcripts during a sweep
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
During a sweep, scan the newest transcripts for signs a run did no real work: an unknown command, zero assistant turns, no tool calls, API errors, or all-empty responses.

## Sources
- sources/repos/ControllableModel__SWE-Skills-Bench.md: scripts/traj_healthcheck.py, five named red flags

## History
- 2026-11-17 b91: created from the SWE-Skills-Bench repository
