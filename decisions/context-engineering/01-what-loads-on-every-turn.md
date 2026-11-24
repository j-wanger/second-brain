---
id: context-engineering/1
theme: context-engineering
question: What loads on every turn
status: proposed
ideas:
- keep-loaded-context-small
- knowledge-moves-between-layers
- measure-effective-context-length
- stable-prefix-for-cache
- state-precedence-between-instruction-files
---
**Default:** Instructions, a stated order of precedence between instruction files, and one-line pointers to everything else [[keep-loaded-context-small]] [[state-precedence-between-instruction-files]]. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix byte-stable and the history append-only, so the provider's cache keeps serving it [[stable-prefix-for-cache]].
**Why:** This layer costs tokens every turn and its errors spread to everything the agent does; the best pass rates came from files holding a few content categories, not all of them [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most stale-doc choices to the code [[code-wins-sentence-fixed-stale-docs]].
**Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. How small is small depends on the model's measured effective context length on your workload, not its advertised window [[measure-effective-context-length]].

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 1; ideas placed by the principles dry run (review/principles/)
