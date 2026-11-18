---
name: "Clearing old tool results cost more than it saved"
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
In one run measured for platform docs, context editing (clearing old tool uses or thinking) cost more than it saved, since each clearing pass rewrites the cached conversation.

## Sources
- sources/repos/anthropics__skills.md: cost-optimization.md; second-hand guide figures from Anthropic's runs; models, task counts and trials not stated

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
- 2026-11-17 f-b114: also attached as evidence- to keep-loaded-context-small (verifier b114, log 16080): clearing cost more than it saved, a limit on clearing as a cost saver
