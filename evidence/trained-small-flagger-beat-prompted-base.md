---
name: A fine-tuned small flagger beat the same base model prompted with the rules
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: mixed}
---
As an intent-violation flagger, a fine-tuned Qwen2.5-1.5B caught 95/96 violations with 4/108 false alarms; the same base model prompted with the rules caught 83/96 with 44/108 and 23 invalid outputs; a prompted frontier model caught 94/96 with none.

## Sources
- sources/repos/ricodoco__Governance-Agents.md: exp5/data/judgment_report.txt; one run on a 300-episode sealed set; adapter not released; the training-case generator was written after the author read the sealed set

## History
- 2026-11-18 b152: created from the Governance-Agents repo study
- 2026-11-18 x: attached both for and against small-model-for-narrow-helpers; now one mixed attachment (owner ruling: mixed type)
