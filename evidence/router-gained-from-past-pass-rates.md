---
name: A model router gained from past pass rates in its prompt
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
A Sonnet 4.6 router choosing a model per coding task scored 41.4 zero-shot and 47.7 when its prompt also held per-dimension pass rates from a probing set, a 15.3% relative gain.

## Sources
- notes/items/arxiv-org-abs-2606-22902.md: section 3.1, Table 1

## History
- 2026-11-17 b81: created from the Agent-as-a-Router paper (CodeRouterBench)
- 2026-11-17 f-b81: moved from route-on-early-turn-evidence to match-compute-to-difficulty (verifier b81, log 12302): the gain came from a static pass-rate table, not early-turn evidence
