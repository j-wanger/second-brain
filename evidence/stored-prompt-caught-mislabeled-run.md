---
name: A stored rendered prompt showed a run measured a different preamble
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Each trial stored its rendered instruction and resolved preambles; this showed a run reported as using the default preamble had measured a tuned one, edited uncommitted 35 minutes before the run's first trial.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/codeprobe-2txc/eval_writeup.md and src/codeprobe/core/executor.py; one case found by inspection

## History
- 2026-11-18 b155: created from the codeprobe repo study
