---
name: "Put the how-to-respond instruction in the check's failure message"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep a check silent when clean and cap its findings at 20 plus a count. Put how to respond (ask the user, never add an ignore comment) only in the failure footer, so no always-loaded line is needed.

## Sources
- sources/repos/clirimajeti__codemyrules.md: formatFindings and FOOTER in the hook library (unmeasured)

## History
- 2026-11-17 b119: created from the codemyrules repo study
