---
name: "A suite of 16 tests still passed with its guard removed"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
An agent wrote a guard plus 16 tests for it; a reviewer removed the guard and all 16 tests still passed, so the green suite proved nothing about the guard.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven's motivating case; a single anecdote
- sources/repos/saphan-ai__proven.md: Proven planning answer on the bridge commits; git refused the act one layer earlier, so the tests proved git, not the fix; a single case

## History
- 2026-11-16 b28: created, from Proven
- 2026-11-18 b154: Sources line from the Proven repo study; statement unchanged
