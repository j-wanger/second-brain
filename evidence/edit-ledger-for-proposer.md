---
name: Show the proposer a ledger of past edits with failures capped
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Log each edit with round, component, hypothesis, diff, score change, cost change and accepted flag; show the proposer the last 40 records, with gate failures capped at 4 so aborts do not drown measured evidence.

## Sources
- notes/items/gh-google-research-rrsi.md: rrsi/history.py; meant to stop the proposer redrawing falsified ideas

## History
- 2026-11-16 b21: created from RRSI
