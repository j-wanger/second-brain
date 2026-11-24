---
name: "Cutting retrieved results by score lost the second gold session on multi-session questions"
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: mixed}
---
In a retrieval-only test, autocut on reranked memory results halved the returned window (3256 to 1633 estimated tokens) but lost the second gold session on 68 of 430 questions, none gained, all in types needing more than one session.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; single run, k=5, retrieval only with no reader; token counts estimated

## History
- 2026-11-23 b177: created from gbrain note item 34 (measurement lens)
- 2026-11-23 f-b177: name and statement scoped to retrieval (verifier b177, log 23118): the result is retrieval-only with no reader, so it shows lost gold sessions, not lost answers
