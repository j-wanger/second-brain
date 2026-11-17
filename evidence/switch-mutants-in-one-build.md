---
name: "Build all mutants into one instrumented copy and switch at run time"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Instrument every mutant into one copy of the code, with a runtime switch picking the active one, so it builds once. Keying mutants by syntax-tree path and caching results by the enclosing function's hash re-runs only changed functions.

## Sources
- notes/items/gh-mizchi-mutator.md: mutator instrument.ts and emit.ts in warm Vitest workers; function-hash cache
- notes/items/gh-stryker-mutator-stryker-js.md: StrykerJS syntax-helpers.ts and mutant-placers; a global picks the active mutant
- notes/items/gh-fallow-rs-fallow.md: fallow splices mutation switches into the original text so one instrumented copy carries every mutant; the default scope is changed code only

## History
- 2026-11-16 b28: created, from mutator
- 2026-11-16 b28: Sources line added, from StrykerJS
- 2026-11-16 b57: Sources line from fallow
