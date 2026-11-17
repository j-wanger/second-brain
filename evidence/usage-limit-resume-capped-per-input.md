---
name: Usage-limit auto-resume capped per manual input, failing closed
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Auto-resume only explicit usage-limit failures that upstream will not retry, waiting the later of the reset time and a doubling backoff capped at 300 s. Allow five automatic sends per manual input; unknown goal or approval state blocks resuming.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/design/codex-usage-limit-recovery.md and codex-recovery.ts; the design states a continuation is not exactly-once, so completed operations can repeat (unmeasured)

## History
- 2026-11-17 b97: created from the ccpocket repo study
