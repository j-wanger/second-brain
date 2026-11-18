---
name: An agent reported idle while its background work still ran
kind: finding
attached_to:
  - {to: notify-owner-only-when-needed-or-ended, as: evidence+}
  - {to: turn-end-is-not-work-end, as: evidence+}
---
With one background subagent running a 25-second shell command, the agent emitted results at 5.6 s and 16.5 s and reported idle at 16.5 s while the shell lived; the real completion came at 37.7 s.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/background-work-status.md; one observed run with one SDK version, no repeated trials

## History
- 2026-11-17 b97: created from the ccpocket repo study
- 2026-11-17 b121: also attached to turn-end-is-not-work-end (created from the Cyrus repo study)
