---
name: Send a resumed agent a note when its standing instructions change
status: dropped
kind: technique
attached_to:
  - {to: check-own-instructions-current, as: technique}
---
Hash the freshly rendered system prompt at each wake; when it differs, prepend a system note carrying the changeable sections whole and saying it replaces the session's prompt where they disagree, rather than rotating the session.

## Sources
- sources/repos/enes-alatas__spool.md: StandingInstructionsPreamble and reconcilePrompt; rotating on every prompt change was built and rejected as costing more than it buys

## History
- 2026-11-17 b123: created from the spool repo study
- 2026-11-17 f-b123: dropped (verifier b123, log 17133): check-own-instructions-current prescribes stopping for relaunch, which spool built and rejected; the source is now a Sources line on standing-context-outside-history-or-rerendered and a bound on check-own-instructions-current
