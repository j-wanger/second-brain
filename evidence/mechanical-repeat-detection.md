---
name: Find repeated calls by comparison, with narrow normalization
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
The same call with the same normalized result is a repeat, found by comparison. Normalize only IPs, timestamps and UUIDs; drop a looser rule that matches nothing new. A different result is a recheck, left to judgment.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: LLMaJ/llmaj/preprocess/duplicates.py; identical-retry loops measured at 0.7% of calls

## History
- 2026-11-16 b20: created from the token-waste paper
- 2026-11-16 b39: Sources line added from ctxlint
- 2026-11-16 f-b39: ctxlint Sources line removed (verifier b39, log 5412): ctxlint compares commands only, with no normalized-result rule; now an Implementations line on deterministic-baseline-first
- 2026-11-16 f-fix-b43: correction to the f-b39 History line above (verifier fix-b43, log 6757): the ctxlint item is now the technique flag-repeated-commands-in-transcripts (log 6789), not an Implementations line on deterministic-baseline-first
