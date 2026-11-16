---
name: Retry only the error codes seen in a cited failure
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry exactly the error codes observed, each with a comment citing the issue where it was seen; other platforms never retry. Decide per call too: a read skips retry on not-found, since a missing file may be real.

## Sources
- notes/items/gh-golang-go-blob-master-src-testing-testing-go.md: isWindowsRetryable retries two codes; robustio's per-call mayRetry

## History
- 2026-11-16 b36: created from Go testing.removeAll
