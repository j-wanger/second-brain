---
name: Stop on a dead sandbox after a streak, with one last turn to submit
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count only recognised execution-unavailable errors, once per agent turn; any successful execution resets the streak. After 5 failing turns and a grace period, give one tool-less turn to submit, then end with a distinct limit, keeping the conversation for scoring.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: health.py and solvers.py; 60 s grace; unrecognised diagnostics are left alone because runtime errors can contain a successful exploit's output; no liveness probe; unmeasured

## History
- 2026-11-17 b107: created from the sandbox escape bench repo study
