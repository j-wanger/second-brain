---
name: The full CI log was among the worst contexts for diagnosis
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
Diagnosing 35 CI failures single-shot, the raw log scored 0.353 at 275,248 tokens per case, a grep-else-tail hybrid 0.666-0.670 at 19,753-19,844 tokens, and the last 200 lines alone 0.614 at 6,108 tokens.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report leaderboard; ground truth drafted by a model and checked by one author; 3 debugger families from 2 vendors; the router's 120k threshold was tuned on this corpus; per-case variance can move means by 0.05; 20 historical provider-error exclusions counted as zero-score abstentions; gpt-5-mini cells vary 0.02 across reruns

## History
- 2026-11-17 b124: created from the LogDx repo study
- 2026-11-17 f-b124: Sources line keeps the stated limits on zero-scored provider errors and rerun variance (verifier b124, log 17293)
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
