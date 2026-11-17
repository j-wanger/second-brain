---
name: One run carried checked facts across a session rollover
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
In one run of 2 sessions x 4 turns on one binary, a tool-checked ledger carried 15 grounded facts across the rollover, with 2 guesses refuted and 0 false accepts; the second session started from the ledger, not a summary.

## Sources
- sources/repos/2akouwu__reverify.md: README, Claude Agent SDK driver on one DLL; one run, model version not stated

## History
- 2026-11-17 b86: created from the reverify repo note; an observed run of state persisted before a session end
