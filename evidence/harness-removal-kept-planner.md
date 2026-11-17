---
name: Removing harness parts one by one on a newer model kept the planner
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Removing harness parts on a newer model: sprints were dropped, the planner was kept because without it the generator under-scoped, and the evaluator was cut to one end-of-run pass. Single runs.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: single runs; taste-heavy apps

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
