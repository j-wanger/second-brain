---
name: A stop hook submits work the agent forgot to submit
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
As a safety net for workers that finish but forget to submit, a stop hook checks whether the submit command already ran and whether the worker holds commits, stashes or dirty work, and runs the submit itself.

## Sources
- sources/repos/gastownhall__gastown.md: internal/cmd/tap_polecat_stop.go, the idle-worker problem; unmeasured

## History
- 2026-11-17 b127: created from the Gas Town repo study; refuse-end-with-unpublished-work refuses the end and hands the agent the commands, this one acts for it
