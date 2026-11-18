---
name: "Re-check agent instructions by their effect on every edit and release"
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
Their effect can change silently with a harness release, a new model behind an alias, or a one-line edit. Re-run behavioural checks of them on each such change.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: README frames instruction files as untested code that drifts with harness releases, alias model swaps and teammates' edits; the tool re-runs eval cases on every PR and harness release (unmeasured)

## History
- 2026-11-18 c: demoted from idea recheck-instructions-on-every-release: 'Re-run behavioural checks of them on each such change' is a way to 'check a setting by the behaviour it changes', applied to rule files, skills and hooks; its own statement opens 'Applied to agent instructions'.
