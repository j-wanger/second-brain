---
name: "Variant-based differential testing beat test-generation baselines"
kind: finding
attached_to:
  - {to: repaired-variants-as-differential-oracle, as: evidence+}
---
With gpt-3.5-turbo, F1 was 41.31 / 42.35 / 51.34 on TrickyBugs C++ / Python / EvalPlus against 24.95 / 36.20 / 35.76 for the best baseline; recall stayed low.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: Section 6, weak baselines on an old model; deepseek-v3 F1 about 59.5
- sources/repos/RinCloud__TrickCatcher.md: the notebook prints F1 0.4131287852019906 for k=10 variants on TrickyBugs C++ and 0.047290005886425956 for chat-written tests with predicted outputs; model not stated in the repo

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
- 2026-11-16 f-fix-b59: moved from independent-verifier to the new repaired-variants-as-differential-oracle (verifier fix-b59, log 9672; verifier b55, log 8370)
- 2026-11-17 b103: Sources line from the TrickCatcher replication package
