---
name: Retry a retryable failure with growing jittered sleeps under a fixed cap
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Return at once unless the error is retryable. Otherwise sleep from 1 ms, each step 1x to 2x the last at random, stop before a sleep would cross 2 s, and return the last error.

## Sources
- notes/items/gh-golang-go-blob-master-src-testing-testing-go.md: Go testing.removeAll; the 2 s cap is named arbitraryTimeout, chosen, not measured

## History
- 2026-11-16 b36: created from Go testing.removeAll
