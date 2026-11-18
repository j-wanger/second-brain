---
name: "An eval on the engine's own seed examples scored perfect"
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A change classifier's eval scored 1.000 on every metric over 32 examples, but each was among its own seed examples, so it showed seed reproduction, not generalisation; on 14 fixtures from the target project its gate failed, partly by design.

## Sources
- sources/repos/saphan-ai__proven.md: Proven hackathon/DESIGN.md scorecards; the 14-fixture failure (clarification_rate 0.429 against a 0.25 ceiling) is by design; two metrics had no positive examples; no cost, speed or lost-finding measure

## History
- 2026-11-18 b154: created from the Proven repo study
