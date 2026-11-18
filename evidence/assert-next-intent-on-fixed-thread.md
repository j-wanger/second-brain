---
name: Unit-test a prompt by the next action it picks on a fixed thread
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Test a prompt by giving the model a fixed thread and asserting the intent of the next step it chooses.

## Sources
- notes/items/gh-humanlayer-12-factor-agents.md: BAML test blocks with @@assert on intent; unmeasured

## History
- 2026-11-16 b60: created from the 12-Factor Agents repo study
- 2026-11-17 b131: Sources line from the 12-factor agents repo study
- 2026-11-18 f-b131: humanlayer__12-factor-agents line removed (verifier b131, log 18142): same BAML test of the same repository cited twice
