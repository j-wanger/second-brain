---
name: Resume after a usage limit at its stated reset time
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When an agent stops on a usage-limit message, parse the stated reset time, wait 2 minutes past it, then send continue; a fresh limit message re-arms the timer, covering clock skew and parse errors.

## Sources
- sources/repos/Ark0N__Codeman.md: src/session-auto-ops.ts (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
