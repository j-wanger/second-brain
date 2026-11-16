---
name: Retry faults once, never a wrong-shape answer
aliases: [degraded source, exit 2 never empty]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Retry once after a jittered delay on faults (stall, rate limit, dead process, empty answer), never on a wrong-shape answer; mark that source degraded. If every source is degraded, exit with an error, never a clean empty report.

## Sources
- notes/items/gh-umputun-revmux.md: revmux's fault classification and exit code 2

## History
- 2026-11-16 b8: created from revmux
