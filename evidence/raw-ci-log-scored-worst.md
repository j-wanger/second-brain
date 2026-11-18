---
name: The full CI log was among the worst contexts for diagnosis
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Diagnosing 35 CI failures single-shot, the raw log scored 0.353 at 275,248 tokens per case, a grep-else-tail hybrid 0.666-0.670 at 19,753-19,844 tokens, and the last 200 lines alone 0.614 at 6,108 tokens.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report leaderboard; ground truth drafted by a model and checked by one author; 3 debugger families from 2 vendors; the router's 120k threshold was tuned on this corpus; per-case variance can move means by 0.05

## History
- 2026-11-17 b124: created from the LogDx repo study
