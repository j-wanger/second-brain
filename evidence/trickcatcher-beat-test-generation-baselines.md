---
name: "Variant-based differential testing beat test-generation baselines"
kind: finding
attached_to:
  - {to: repaired-variants-as-differential-oracle, as: evidence+}
---
With gpt-3.5-turbo, F1 was 41.31 / 42.35 / 51.34 on TrickyBugs C++ / Python / EvalPlus against 24.95 / 36.20 / 35.76 for the best baseline; recall stayed low.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: Section 6, weak baselines on an old model; deepseek-v3 F1 about 59.5

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
- 2026-11-16 f-fix-b59: moved from independent-verifier to the new repaired-variants-as-differential-oracle (verifier fix-b59, log 9672; verifier b55, log 8370)
