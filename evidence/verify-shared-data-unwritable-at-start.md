---
name: "Check at startup that the agent cannot write shared task data"
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Run the agent as its own unprivileged user, make shared task data read-only (files 0444, folders 0555), and at startup try to write and delete there as that user, so a broken permission setup shows before the run.

## Sources
- sources/repos/preferencemodel__terminal-bench-4-karotte-port.md: check_permissions.py tests run through runuser as the student user; unmeasured

## History
- 2026-11-18 b149: created from the Terminal-Bench Karotte port repo study
