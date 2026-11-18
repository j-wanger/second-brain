---
name: Score by exact match and send only unparsable replies to a fixed judge
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score multiple-choice answers by exact letter match and send only unparsable replies to a model judge, which passes a reply only if it commits to exactly one correct option. Fix one judge model at temperature 0 across compared backbones.

## Sources
- sources/repos/hexuan21__MemoryTax.md: common/judge/prompts.py; the fixed judge keeps backbone score differences apart from judging ability

## History
- 2026-11-17 b131: created from the Memory Tax repo study
