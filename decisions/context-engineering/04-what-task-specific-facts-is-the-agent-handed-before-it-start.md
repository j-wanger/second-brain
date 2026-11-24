---
id: context-engineering/4
theme: context-engineering
question: What task-specific facts is the agent handed before it starts?
principle: 'Hand the agent facts it would otherwise guess: which tests or checks already fail, which existing parts to build on, and an edit location where tested to help.'
check: 'Read the handoff the agent receives at task start. Met: it states which tests or checks already fail before the agent starts (or that all pass), names existing components or earlier verified work to reuse, and any edit location given names exact lines and extent and was compared with and without on the model in use. Partial: baseline status or the reuse list is missing, or a location is given untested or as a file path alone. Gap: neither baseline status nor reusable parts are stated. Not applicable: the task has no pre-existing checks and no reusable parts.'
status: proposed
ideas:
- build-on-what-the-workspace-holds
- tell-agent-pre-existing-failures
- give-the-located-target
loose:
- assemble-one-shot-prompt-by-part
- represent-prompt-data-for-the-model
from:
- context-engineering/5
audit: passes
---
**Default:** Hand the agent facts it would otherwise guess: which tests or checks already fail, which existing parts to build on, and an edit location where tested to help. Earlier verified work in the workspace counts as something to build on. Give a location as the exact lines and their extent beside the instruction, not as a file path alone.
**Why:** Left alone, agents copy precedent only from files they edit and otherwise fall back on shared defaults, and an agent unaware of pre-existing failures cannot tell its own breakage from them. On deletion edits models found the right file for over 92% of targets but the exact line in about half, and giving exact spans raised every model (6.5 to 31.5 points) where an explicit instruction did not; a file-and-line pointer cut a fixing agent's tool calls by 45% with fixes unchanged (one small fixture). Gains differ by model: naming the target line helped GPT-4-class models by about 10 points while eight of sixteen models gained little.
**Changes when:** The facts are easy to find in the workspace (agents found planted facts themselves and every arm passed): handing them adds little. The model in use gains little from a named location (as half the models in one test did): after a with-and-without comparison, drop the location and keep the rest.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
