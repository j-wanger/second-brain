---
name: "An automatic fix is closed only by re-running each finding's evidence"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
The fixer gets every proved finding and its evidence for one patch; re-run each finding's own test, query or tool on the patched change; an instrument that did not run never counts as closed. One attempt, then fixed-waiting-for-a-person or rejected.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/agent/autofix/autofix.go and ADR-0050; unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study
