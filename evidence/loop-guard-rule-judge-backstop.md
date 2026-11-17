---
name: Detect a stuck run by rule gate, then judge, with a backstop the judge cannot veto
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A free rule gate (18+ calls with one repeated failure, or 8+ errors) runs first, then a model judge needing 0.7 confidence; a backstop fires at 2.5x the repository's p90 good-run turns. No verdict stops the turn.

## Sources
- notes/items/gh-microsoft-tokeneconomizer.md: loopguard/rules.py and envelope.py; thresholds calibrated on SWE-Bench sessions
- conflicts with: turn-budget-from-successes

## History
- 2026-11-16 b53: created from the TokenEconomizer repo
