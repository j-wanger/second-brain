---
name: Require graders to reject standard wrong outputs and not leak the answer
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Every hidden grader must reject six standard mutations of the reference output (empty, truncated, reversed lines, renamed field, off-by-one number, wrapped in a list), and a lint flags feedback strings that embed the expected value.

## Sources
- sources/repos/hyang0129__onlycodes.md: artifact_negative.py and check_grader_leaks.py (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
