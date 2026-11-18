---
name: At stop, restate the goal and answer yes or no
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When the agent tries to stop, have it write the user's goal verbatim and answer only yes or no whether it is met now, reject named progress rationalizations as stop reasons, and require planned verification steps actually run.

## Sources
- sources/repos/blader__taskmaster.md: taskmaster-compliance-prompt.sh; the user's latest stop or skip instruction overrides it (unmeasured)

## History
- 2026-11-17 b116: created from the taskmaster repo note
