---
name: Oracles judged a correct assertion wrong when the code was buggy
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Every model lost accuracy on a correct assertion when the code was buggy: GPT-5-mini scored 92.45% with correct code but 65.39% with buggy code, the class shown; 19 points apart without it. More code shown widened the gap.

## Sources
- notes/items/arxiv-org-abs-2410-21136.md: Tables 1 and 7; DeepSeek V3 55.2% to 39.0%; Java only, older models plus one reasoning-model rerun of RQ1 only

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper
