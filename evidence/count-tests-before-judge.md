---
name: Allow an edit that adds exactly one test by code, before any model judge
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
For a test-file edit, count test definitions in the old and new content with syntax patterns; allow an edit that adds exactly one test with no model call, and send only other edits to the model judge.

## Sources
- notes/items/gh-nizos-tdd-guard.md: src/hooks/testCounter.ts with ast-grep patterns

## History
- 2026-11-16 b53: created from TDD Guard
- 2026-11-18 b144: Sources line from the TDD Guard repo
- 2026-11-18 f-b144: nizos__tdd-guard line removed (verifier b144, log 19491): the b53 note line already sources this test counter; a paper and its own repo, or a second study of one repository, is not a second source
