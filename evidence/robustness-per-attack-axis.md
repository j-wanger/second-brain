---
name: Memory robustness differed per attack
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Memory robustness differed per attack: one design withstood capacity and flooding attacks but fell from .85 to .05 under 0.9 label noise from halfway; another held .39 to .38 under poisoning but plateaued at .5-.7.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem synthesis notes; synthetic PropWorld, Qwen3.6-27B, ground-truth-fed, one run per configuration

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
