---
name: Warn at session start when code changed but its doc did not
kind: technique
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: technique}
---
A session-start hook reads the last 10 commits and warns when a subsystem's code changed but none of its docs did, suppressing low-priority subsystems and dismissing a warning after two showings.

## Sources
- notes/items/arxiv-org-abs-2602-20478.md: context-drift-check.py; it also flags a debugging-heavy session as a cue to write a doc; unmeasured
- sources/repos/arisvas4__codified-context-infrastructure.md: the shipped hook script and instruction file; HIGH drift means update the doc before other work, MEDIUM means ask the user; the README claims a cross-reference check every session start that the hook does not run; unmeasured

## History
- 2026-11-16 b58: created from Codified Context (arXiv 2602.20478)
- 2026-11-17 b115: Sources line from the companion repo; statement unchanged
