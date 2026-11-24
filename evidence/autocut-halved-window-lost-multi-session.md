---
name: "Cutting retrieved results by score lost multi-session answers"
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: mixed}
---
Autocut on reranked memory results halved the returned window (3256 to 1633 estimated tokens) but lost 68 of 430 questions with none gained, all in question types needing more than one session: the saving cost the second gold session.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; single run, k=5, retrieval only with no reader; token counts estimated

## History
- 2026-11-23 b177: created from gbrain note item 34 (measurement lens)
