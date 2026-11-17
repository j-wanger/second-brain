---
name: "A name validator was worth about twice the self-reflection loop"
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
Removing the whole planner cost 19.7% (GPT-4o) and 21.4% (Mistral) of tddScore; removing only the reflect loop 6.5% and 7.4%; removing only name validation 12.6% and 14.0%.

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Table 6; one run per setting, greedy decoding, no significance test

## History
- 2026-11-16 b55: created, from the Otter paper note
