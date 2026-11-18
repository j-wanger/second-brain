---
name: Classify run failures by pattern with a remedy and a retryable flag
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Match a failed run's error against known patterns, each giving a category, remedy text and a retryable flag, so permanent failures such as bad credentials or secondary rate limits are not retried blindly.

## Sources
- sources/repos/jonwiggins__optio.md: packages/shared/src/error-classifier.ts (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
