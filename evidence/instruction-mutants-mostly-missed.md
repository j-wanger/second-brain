---
name: Most instruction-file sabotages went uncaught, many as model defaults
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
A mutation run over one agent's instruction files caught 7 of 19 sabotages for $4.59; 7 of the 12 misses were rules the model followed with no instructions loaded. Each model-default verdict rests on one run.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: docs/mutation/result.json; the guide calls a single miss "a lead, not a verdict"

## History
- 2026-11-16 b37: created from config-drift-checker
