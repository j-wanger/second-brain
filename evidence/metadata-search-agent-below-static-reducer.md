---
name: A log-search agent starting from metadata scored below a static reducer
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: mixed}
---
On 16 CI-log cases, a search agent given only metadata (8 tool calls, 16000 observation tokens) scored macro 0.716 against 0.771 for a static grep-else-fallback reducer, losing on dev (0.552 vs 0.775) but ahead on holdout and stress (+0.027, +0.028).

## Sources
- sources/repos/eyuansu62__LogDx.md: legacy report on a superseded 16-case corpus, one model, prompt and budget; the authors call it directional, not statistical, and keep it exploratory; 61.1k agent tokens per case

## History
- 2026-11-23 b179: created from LogDx note item 11 (measurement lens)
