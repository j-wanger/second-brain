---
name: Trim only the shown view of state, and score against the full state
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Show a bounded view of unbounded state: recent facts, proof-grade facts pinned, a one-line index, the rest pulled on demand. Trim only the view; score against the full state, so hiding a fact never makes restating it pay.

## Sources
- sources/repos/2akouwu__reverify.md: reverify ledger.py established(max_facts) and agent.py trim ladder, most redundant material first

## History
- 2026-11-17 b86: created from the reverify repo note; a bounded always-loaded view with fetch on demand, plus the rule that trimming the view must not change scoring
