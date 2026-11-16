---
name: Scanning trajectories could not cleanly separate cheating from normal use
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
After a git-history leak, detecting which runs had used it by scanning trajectories was very difficult: git commands are legitimate, so scans could not cleanly tell cheating from normal use.

## Sources
- notes/items/gh-swe-bench-swe-bench-issues-465.md: SWE-bench issue 465 thread; a qualitative report, no detection rates given; the team fell back to filter scripts plus model-assisted search

## History
- 2026-11-16 b23: created from SWE-bench issue 465
