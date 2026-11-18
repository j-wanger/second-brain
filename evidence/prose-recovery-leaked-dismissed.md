---
name: Recovering findings from prose leaked dismissed hypotheses
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
Turning a finder's prose-only output into findings with a prompt asking for every finding the prose describes leaked dismissed hypotheses: 13 and 12 findings from 8 and 7 of 18 dismiss cases. A replacement prompt scored 40/40 on three models.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/prose-recovery; 32 hand-written cases with invented code, two runs per model

## History
- 2026-11-18 b136: created from the kodus-ai repo study
