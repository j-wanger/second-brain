---
name: "Sound contracts let a verifier kill most mutants"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Sound-and-kill-all-mutants rates were 13-30% with contracts against 3-5% with postconditions only; a sound contract let the verifier kill 69-74% of mutants against about 11-13%.

## Sources
- notes/items/arxiv-org-abs-2510-12702.md: Table 2, HumanEval+

## History
- 2026-11-16 b55: created, from the NL2Contract paper note
