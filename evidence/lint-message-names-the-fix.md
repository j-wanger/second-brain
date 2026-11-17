---
name: A lint failure is a short order naming the replacement
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Write each check's failure message as a short order that names the exact replacement, such as "Use MetaError instead of Error", so the agent can fix the break from the message alone.

## Sources
- notes/items/gh-factory-ai-eslint-plugin.md: rule messages in the plugin and its post; no measurements reported
- notes/items/martinfowler-com-articles-harness-engineering-html.md: lint messages carry the fix; dependency-cruiser errors restate the layering rule, and a script summarises mutation results instead of dumping JSON (unmeasured)

## History
- 2026-11-16 b36: created from Factory's lint plugin
- 2026-11-16 b48: Sources line added from Böckeler's harness-engineering article
