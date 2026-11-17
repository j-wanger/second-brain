---
name: Early wrap-up near the believed context limit came and went with the model version
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
One model wrapped up work early as it neared what it believed was its context limit; compaction did not cure it, so context resets were needed. The next model version largely removed the behavior, and the harness dropped resets.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: qualitative; model-specific
- notes/items/anthropic-com-engineering-managed-agents.md: the same example: resets added for one model's context anxiety were useless on the next (vendor anecdote, no measurement)

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
- 2026-11-16 b64: Sources line from Anthropic's Managed Agents post
