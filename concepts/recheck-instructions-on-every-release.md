---
name: Re-check agent instructions by their effect on every edit and release
aliases: [instruction drift, CI for agent instructions]
kind: process
parent: check-a-setting-by-its-effect
io: {input: an agent's instruction files, skills and hooks, operation: "run behavioural eval cases for them on every edit and on each harness or model release", output: a regression attributed to the edit, the model or the harness}
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: record-harness-version, type: overlaps, why: "shared: a harness or model change can move results with the setup unchanged; differs: that one records versions to attribute results, this one re-runs the instruction checks whenever any of the three changes"}
  - {to: check-agent-config-in-code, type: overlaps, why: "shared: instructions can stop working while the agent runs on; differs: that one checks the configuration's form, this one its behavioural effect over time"}
status: dropped
demoted_to: recheck-instructions-on-every-release
---
Applied to agent instructions (rule files, skills, hooks): their effect can change silently with a harness release, a new model behind an alias, or a one-line edit. Re-run behavioural checks of them on each such change.

## Implementations
- sources/repos/jameskomo__config-drift-checker.md: README frames instruction files as untested code that drifts with harness releases, alias model swaps and teammates' edits; the tool re-runs eval cases on every PR and harness release (unmeasured)

## History
- 2026-11-17 b133: created from the config-drift-checker repo study as a child of check-a-setting-by-its-effect: it adds that an instruction's effect drifts with harness, model and edits, so the check recurs on each change
- 2026-11-18 c: demoted to technique recheck-instructions-on-every-release on check-a-setting-by-its-effect: 'Re-run behavioural checks of them on each such change' is a way to 'check a setting by the behaviour it changes', applied to rule files, skills and hooks; its own statement opens 'Applied to agent instructions'.
