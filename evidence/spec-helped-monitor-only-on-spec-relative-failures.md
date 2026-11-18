---
name: The task spec helped a run monitor only on spec-relative failures
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Given the task spec, a run-prefix failure monitor's recall on spec neglect rose from 3% to 22% and on silent failures from 14.2% to 28.4%, while self-revealing environment errors barely moved (38% to 42%).

## Sources
- sources/repos/xz-Sean__cli_trajectory_analysis.md: the replication package's docs/oracle_VARIANTS.md per-trigger table; Sonnet 4.6, temperature 0, one run

## History
- 2026-11-18 f-b164: created (verifier b164, log 21702): the per-trigger split moved out of spec-raised-monitor-recall, whose paper note already cites this same package, into its own finding
