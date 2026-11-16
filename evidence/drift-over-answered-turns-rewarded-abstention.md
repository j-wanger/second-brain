---
name: Drift scored only on answered turns rewarded not answering
kind: finding
attached_to:
  - {to: obligations-before-prohibitions, as: evidence+}
---
Drift was computed only over turns where a system returned products. Baselines answered on 65% and 44% of constrained turns, the evaluated system on 100%, so near-zero baseline drift partly reflected not answering.

## Sources
- notes/items/neurips-cc-virtual-2026-172912.md: abstract of the authors' audit of their own drift rate

## History
- 2026-11-16 b12: created from the persistent constraint compliance audit
