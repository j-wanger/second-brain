---
name: Score when relevant questions come and whether the number of rounds fits the gap
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Beside pass@1, score clarification with an nDCG over per-turn key-question hits, rewarding early relevant questions, and a Gaussian penalty, with sigma 0.425 times K, on asking more or fewer rounds than the K needed.

## Sources
- sources/repos/fangz-cs__ClarifyCodeBench.md: clarifycodebench/metrics.py, TKQR and ORA (unmeasured)

## History
- 2026-11-17 b125: created from the ClarifyCodeBench repo study
