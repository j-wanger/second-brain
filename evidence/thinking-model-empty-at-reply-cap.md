---
name: A thinking model returned an empty review at an 8192-token reply cap
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: thinking-can-eat-the-reply-cap, as: evidence+}
---
A review call to a thinking model with an 8192-token reply budget came back empty, since reasoning used the budget before the JSON; review budgets were raised to 16384 tokens.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/beta/reefine/README.md; a single observed occurrence, model not named

## History
- 2026-11-17 b95: created from the Reef repo study
- 2026-11-17 b113: also attached to the new idea thinking-can-eat-the-reply-cap; statement unchanged
