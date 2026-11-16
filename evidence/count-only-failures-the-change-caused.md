---
name: Count only failures the change caused
kind: technique
attached_to:
  - {to: small-shards-localize-failures, as: technique}
---
When testing a change, ignore failures that predate it on the base and recently flaky tests, so only failures the change caused count against it.

## Sources
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Google's Rosie; the note warns that silently skipping flaky tests can hide real failures

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post
- 2026-11-16 b16: Sources line from the computational-resources flaky-test study; statement unchanged
- 2026-11-16 f-b16: computational-resources flaky-test Sources line removed (verifier b16: the note advises against adding a throttled CI leg at all; it shares the rationale but does not ignore base-predating or flaky failures)
