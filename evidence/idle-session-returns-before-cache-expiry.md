---
name: "An idle session rarely returned before its prompt cache expired"
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
From one harness's own usage, a real request arrived before an idle session's prompt-cache entry expired with probability 0.15, and per-session estimates predicted no better than that constant.

## Sources
- sources/repos/earendil-works__pi.md: cache-warmer.ts code comment; no sample size, period or model given

## History
- 2026-11-17 b122: created from the pi repo note
