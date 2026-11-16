---
name: Keep a planted bug only if the test environment can observe it
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Before a planted bug enters the set, run it under the test environment beside the correct versions; keep it only if its state differs in a value that environment exposes. Bugs in stubbed behaviour make any catch or miss noise.

## Sources
- notes/items/gh-jsdom-jsdom.md: a DOM library with layout stubbed to zero and no Tab navigation; the filter is proposed for UI mutants, not run

## History
- 2026-11-16 b22: created from jsdom
