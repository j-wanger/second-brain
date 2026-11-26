---
id: agent-memory/6
theme: agent-memory
question: How does memory enter the agent's context, and through what search?
principle: Let the agent fetch memory itself through searches it runs, repeatedly and on request, rather than injecting memory into every turn.
check: 'Inspect the prompt-assembly code, the memory search path and one logged multi-turn run. Met: memory reaches context through an agent-callable search tool the agent calls repeatedly; any start-of-task preload holds only trusted-origin entries or a fixed pointer list; no retrieved memory is re-inserted every turn (a used-against-cap status line or a fixed pointer list does not count); each non-keyword retrieval signal was added after an eval where the same agent with keyword search alone scored lower on the task metric. Partial: a per-turn line carries memory-derived content limited to item ids or one short line, or a non-keyword signal''s comparison used retrieval recall only or a different agent. Gap: retrieved memory or the whole store is injected every turn, untrusted entries are preloaded, or a non-keyword backend ships with no comparison. Not applicable: no memory store to recall from.'
status: proposed
ideas:
- memory-timing-schedule
- retrieve-by-current-step
- agent-search-over-memory-backend
- hybrid-retrieval
loose:
- share-memory-as-widely-as-users-expect
from:
- agent-memory/6
- agent-memory/7
audit: open
---
**Default:** Let the agent fetch memory itself through searches it runs, repeatedly and on request, rather than injecting memory into every turn. Start with keyword search, adding embedding, entity or graph signals, fused by rank, only where they beat the same agent's keyword search on the task metric. Preload at task start only trusted-origin entries or a fixed pointer list, and mid-task key lessons to the current step type (reproduce, edit, verify), not whole-task similarity. This covers recall from the memory chosen under [decision: "What must memory enable across sessions or projects, and what is the simplest design that meets those needs?"]; loading permitted raw history into a single call is context engineering's; a used-against-cap status line is governed by [decision: "What does the agent get on every turn, and what does it fetch on request?"], while any other per-turn memory-derived line falls under this decision.
**Why:** Help the agent requested beat help pushed to it, an always-on memory block mostly restated itself at much higher cost, and injecting all memory at start was far more exploitable than on-request retrieval in one benchmark. Agent-run search beat one-shot retrieval over the same store, keyword search matched embeddings at a fraction of the latency once raw text was indexed, and the best retriever flipped by task family.
**Changes when:** Constraints must hold over a long run: checkpoint re-delivery helped some models but left violations unchanged for others, so test it per model. A step-keyed store built online is still filling (it trailed no memory for its first 200 tasks): rely on plain on-request search until it holds enough lessons. The reader model skips search (weak-model agents answered without opening the history file): test a one-shot prefetch, whose one win was confounded by format. Large codebases or prose corpora, multi-hop questions, or a paraphrase class keyword search misses: semantic search gained on large repositories and typed links beat grep on multi-hop questions, so run the added-signal comparison there first.

## Open
- Cross-reference and not-applicable case changed 2026-11-26 for the reframed agent-memory/1 (sources/owner/2026-11-26-walkthrough-agent-memory-1-purpose-and-design.md): the earlier audit does not cover the changed scope text. Re-audit of that scope change pending (audit open); owner adoption of this decision's policy is still pending.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-26: cross-reference and not-applicable case updated for the reframed agent-memory/1 (owner walkthrough): raw-history loading is no longer decided there; no other change to this decision's policy.
- 2026-11-26: audit passes -> open for the cross-reference change only.
