---
name: Billing cached input at the full rate overstated loop cost
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Cost code that never read cached-input counts billed every cached token at the full rate; on an 80%-cached agent-loop turn, with cached input priced at a tenth, input cost came out about 3.6 times too high.

## Sources
- sources/repos/navels__neal.md: CHANGELOG entry for OpenAI-compatible runs; the 3.6 is the changelog's own arithmetic for one turn shape

## History
- 2026-11-18 b143: created from the neal repo study
