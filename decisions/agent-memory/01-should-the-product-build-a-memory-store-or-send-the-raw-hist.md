---
id: agent-memory/1
theme: agent-memory
question: Should the product build a memory store, or send the raw history?
principle: Send the raw history whole while it fits the model's measured effective context; build a memory store only where it beats that, on your own eval, in accuracy or cost.
check: 'Inspect the eval suite and the context-assembly code. Met: a measured effective context length (not the advertised window) is recorded for the model; when history is under it, the full raw history is sent; any memory store in production was scored against the same model given the full raw history (truncated to the measured length when larger) on the same tasks, with accuracy and cost per query reported, and won on at least one. Partial: the comparison exists but uses a different reader, or reports accuracy or cost only. Gap: a store is in use with no full-history comparison. Not applicable: no store and history always sent whole.'
status: proposed
ideas:
- memory-must-beat-raw-history
- precompute-before-the-question
loose:
- memory-index-retrieve-read
from:
- agent-memory/1
audit: passes
---
**Default:** Send the raw history whole while it fits the model's measured effective context; build a memory store only where it beats that, on your own eval, in accuracy or cost. Compare against the same reader given the full history, and price a store's build by uses to break even (build cost over saving per query). A digest precomputed before the question counts as a store. For the session's own history this outranks the every-turn minimum of [decision: "What does the agent get on every turn, and what does it fetch on request?"], which governs instructions and standing knowledge.
**Why:** While history fit, raw history usually matched or beat memory on accuracy, and a retriever tied full context only once factors were controlled one at a time. One memory build cost more than a whole full-context rollout and paid back only after hundreds of questions.
**Changes when:** History exceeds the measured effective context: memory agents then beat budget-truncated full context on weekly recall, though full context still won on a recommending task, so re-test per task. A store keeps most of full-context accuracy at a fraction of the tokens and your traffic makes that cost decisive (one memory product's gain was cost, with full context still scoring highest).

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
