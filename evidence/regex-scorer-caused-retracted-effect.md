---
name: A reported effect was retracted because a regex scorer caused it
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A reported 70% vs 100% effect between coordination arms was retracted once found to come from the regex scorer, not the agents; scoring moved to parsed fields.

## Sources
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench section 7; one live scorer still matches regexes in code

## History
- 2026-11-17 b72: created from NP-Bench
