---
name: One test per belief, at the cheapest boundary that proves it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Write one test per belief about the code, at the cheapest boundary that proves it.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: tests/AGENTS.md; about 5,100 tests over about 160k lines; test-authoring-questions instead puts each contract's owner test at its strongest boundary
- notes/items/gh-agent-of-empires-agent-of-empires.md: AGENTS.md test rules: every test passes alone, pick the cheapest test that can catch the regression, no tests of constants or getters, table cases, no fixed sleeps

## History
- 2026-11-16 b37: created from worktrunk
- 2026-11-16 b44: Sources line added from Agent of Empires
