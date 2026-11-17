---
name: Each checker rule's fixture lists what it must flag and what it must pass
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test each checker rule with a fixture pair: an input fixture plus a declarative file listing which targets the rule must flag and which it must pass, so the rule is scored on both sides.

## Sources
- notes/items/gh-dequelabs-axe-core.md: test/integration/rules/<rule>/<rule>.html plus a JSON file of expected violations and passes

## History
- 2026-11-17 b80: created from the axe-core repo study
