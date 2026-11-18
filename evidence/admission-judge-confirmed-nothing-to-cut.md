---
name: A tool-output admission judge spent most judge input confirming nothing to cut
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
In one retrospective of an agent's own sessions, a judge screening long tool output dropped nothing across 194 batches and 2,412 chunks, yet took about 54.0% of recorded judge input tokens.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/08-jev-retrospective.md; observational, no same-task control without the judge; the authors call for better cheap pre-screening of candidates, not a looser drop threshold

## History
- 2026-11-18 b151: created from the mu repo study
