---
name: Record each planted bug's result with which tests killed it
aliases: [mutation report schema, killedBy ledger]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For each planted bug, record a stable id, a status (Killed, Survived and others) and the ids of the tests that failed on it, so you can see which test caught which bug and diff two suites per bug.

## Sources
- notes/items/gh-stryker-mutator-mutation-testing-elements.md: the shared mutation-testing report schema; the per-planted-bug use is the note author's proposal, and stable test ids across runs are unverified
- notes/items/gh-vitest-dev-vitest.md: Vitest's JSON reporter gives per-test assertionResults (title, status, failure messages), from which a mutant-by-test kill matrix follows directly
- notes/items/gh-stryker-mutator-stryker-js.md: StrykerJS JSON reporter, schema 3.8.4: status set plus killedBy and coveredBy
- notes/items/stryker-mutator-io-blog-announcing-stryker-js-5-brave-new-dimension.md: stopping at the first failing test records one killer per mutant, so attribution depends on test order; record every failing test id (bail off, at a run-time cost)

## History
- 2026-11-16 b10: created from the mutation-testing-elements schema
- 2026-11-16 b24: gained a Sources line from Vitest
- 2026-11-16 b28: Sources line added, from StrykerJS
- 2026-11-16 b29: Sources line from the StrykerJS 5 post; statement unchanged
- 2026-11-16 b39: Sources line added from the Node.js test runner docs
- 2026-11-16 f-b39: Node test runner Sources line removed (verifier b39, log 5539): node:test gives stable test ids but records no bug kills; the tally is the note author's proposal
