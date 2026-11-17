---
name: Removing harness parts one by one on a newer model kept the planner
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Removing harness parts on a newer model: sprints were dropped, the planner was kept because without it the generator under-scoped, and the evaluator was cut to one end-of-run pass. Single runs.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: single runs; taste-heavy apps
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: the companion post: as models improved, sprints, per-sprint evaluation and context resets were removed; the planner and evaluator stayed (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
- 2026-11-16 f-b49: Sources line from the effective-harnesses post (verifier b49, log 7229), moved from scaffolding-expires-with-the-model
