---
name: Model-written unified diffs mostly failed to apply
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
In development testing, unified diffs written by the model failed to apply on 7 of 9 attempts, which led the authors to build patches with code from search/replace blocks.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: the 7 of 9 count is from development tries, not a controlled comparison (moved with the result from search-replace-blocks-code-builds-diff)

## History
- 2026-11-17 b132: created from the act-context repository; split out of search-replace-blocks-code-builds-diff, whose statement carried it (a measured result about a technique gets its own file)
- 2026-11-18 f-b132: integrallis__act-context line removed (verifier b132, log 18265): creating the finding is right, but the repo line duplicates the paper line for one 9-attempt observation
