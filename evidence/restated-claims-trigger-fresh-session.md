---
name: Start a fresh session when most recent claims only restate
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Treat a high share of restated claims as drift: start a fresh session when restated claims make up at least 75% of claims over the last 4 turns.

## Sources
- notes/items/gh-2akouwu-reverify.md: reverify/rollover.py lines 486-496; also on request or at a token budget
- sources/repos/2akouwu__reverify.md: rollover.py drift_window 4, drift_ratio 0.75; the hand-off is labelled UNVERIFIED and facts come only from the ledger

## History
- 2026-11-16 b44: created from the reverify repo; a deterministic stuck signal acted on from outside the model
- 2026-11-17 b86: Sources line from a second reverify note
