---
name: Detect a stuck run by rule gate, then judge, with a backstop the judge cannot veto
status: dropped
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A free rule gate (18+ calls with one repeated failure, or 8+ errors) runs first, then a model judge needing 0.7 confidence; a backstop fires at 2.5x the repository's p90 good-run turns. No verdict stops the turn.

## Sources
- notes/items/gh-microsoft-tokeneconomizer.md: loopguard/rules.py and envelope.py; thresholds calibrated on SWE-Bench sessions

## History
- 2026-11-16 b53: created from the TokenEconomizer repo
- 2026-11-16 f-b53: dropped (verifier b53, log 8003): the same loopguard/ mechanism as turn-budget-from-successes stored twice; its repo thresholds moved there as a Sources line; conflicts line removed (verifier b53, log 8004)
