---
name: Show refuted claims to the model as known false
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Keep claims a tool refuted and show them to the model in later rounds as a known-false list it must not propose again; the list holds only tool-refuted facts, never model prose.

## Sources
- notes/items/gh-2akouwu-reverify.md: reverify's ledger refutations, shown as KNOWN FALSE
- sources/repos/2akouwu__reverify.md: ledger.py prints KNOWN FALSE (already refuted; do not propose again)

## History
- 2026-11-16 b44: created from the reverify repo; the next attempt gets what failed, from a check rather than self-report
- 2026-11-16 f-b44: moved from verbal-reflection-on-failure to self-correction-needs-external-signal (verifier b44, log 6392): the list excludes model prose, so it is the outside check picking what is carried forward, not an agent-written diagnosis
- 2026-11-17 b86: Sources line from a second reverify note
