---
name: Executor-checked self-play gained more on larger base models
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Self-play checked by a code executor raised total average by +5.7 on a 3B, +10.2 on a 7B and +13.2 on a 14B Qwen2.5 Coder model, but only +3.2 (16.0 to 19.2) on Llama3.1-8b.

## Sources
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: Absolute Zero Reasoner README table; four base models, no seeds or trial counts, main branch marked under testing

## History
- 2026-11-17 b98: created from the Absolute Zero Reasoner repo study
