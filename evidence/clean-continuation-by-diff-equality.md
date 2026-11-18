---
name: Count a takeover as clean only if it kept the handoff diff and passed
kind: technique
attached_to:
  - {to: score-resumption-after-handoff, as: technique}
---
Count a successor's takeover as a clean continuation only if validation passes, its final diff equals the diff at the handoff point, and only source files changed; record diff sizes beside it.

## Sources
- sources/repos/anjilab__agent-handoff-debt.md: scoring.py clean_continuation; read in code, unmeasured

## History
- 2026-11-17 b113: created from the Handoff Debt repository
