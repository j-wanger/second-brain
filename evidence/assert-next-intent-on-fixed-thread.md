---
name: Unit-test a prompt by the next action it picks on a fixed thread
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Test a prompt by giving the model a fixed thread and asserting the intent of the next step it chooses.

## Sources
- notes/items/gh-humanlayer-12-factor-agents.md: BAML test blocks with @@assert on intent; unmeasured
- sources/repos/humanlayer__12-factor-agents.md: second study: BAML test MathOperation asserts intent multiply on a fixed thread (unmeasured)

## History
- 2026-11-16 b60: created from the 12-Factor Agents repo study
- 2026-11-17 b131: Sources line from the 12-factor agents repo study
