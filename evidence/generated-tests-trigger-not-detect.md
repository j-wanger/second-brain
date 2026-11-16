---
name: Generated tests reach LLM bugs but rarely assert them
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
LLM-generated tests triggered 25-78% of hard LLM-introduced faults (outputs differed from the reference) but detected only 0-10% (an assertion failed). Small Python functions, faults filtered to be hard.

## Sources
- notes/items/arxiv-org-abs-2609-09315.md: Table III, five models, HumanEval+, MBPP, BigCodeBench, NaturalCodeBench; hardest fault per task only

## History
- 2026-11-16 b27: created from the traditional test criteria study
