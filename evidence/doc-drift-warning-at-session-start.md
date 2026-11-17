---
name: Warn at session start when code changed but its doc did not
kind: technique
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: technique}
---
A session-start hook reads the last 10 commits and warns when a subsystem's code changed but none of its docs did, suppressing low-priority subsystems and dismissing a warning after two showings.

## Sources
- notes/items/arxiv-org-abs-2602-20478.md: context-drift-check.py; it also flags a debugging-heavy session as a cue to write a doc; unmeasured

## History
- 2026-11-16 b58: created from Codified Context (arXiv 2602.20478)
