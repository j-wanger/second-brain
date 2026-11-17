---
name: Wait for a child's ready output, and also for its exit
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Wait for a child to be ready by matching its output as each chunk arrives, with no polling or timer, and also resolve when the child exits; otherwise a child that dies before printing costs a full test timeout.

## Sources
- notes/items/gh-microsoft-playwright-blob-main-tests-config-commonfixtures-ts.md: Playwright's waitForOutput counts matches in ANSI-stripped output and awaits the next chunk; it ignores child exit, which the note says to add (inferred benefit, unmeasured)

## History
- 2026-11-17 b83: created from the Playwright child-process fixture study
