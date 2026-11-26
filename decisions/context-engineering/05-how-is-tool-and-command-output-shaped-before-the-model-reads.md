---
id: context-engineering/5
theme: context-engineering
question: How is tool and command output shaped before the model reads it?
principle: Before the model reads tool or search output, reduce it to what the task needs, keep errors and edges, and mark every cap, cut or estimate in the text.
check: 'Run one tool call whose output exceeds the cap, one that fails, and one memory search with a long hit. Met: the oversized output arrives reduced with an in-text marker naming what was cut and how to fetch the rest, the failure''s error text survives the reduction, any partial result or estimate is labelled as such, and the memory hit arrives in the form [decision: "What form is memory kept in, and what is the authority?"] chooses, with its source trail and any cut marked. Partial: output is capped but unmarked, or marked but errors are dropped. Gap: unbounded raw output reaches the model, truncation is silent, or a memory hit loses its source trail or is presented as complete when cut.'
status: proposed
ideas:
- reduce-bulky-input-before-the-model-reads-it
- tool-output-states-its-limits
- shortened-context-keeps-next-action
loose:
- tool-interface-is-context
from:
- context-engineering/6
audit: open
---
**Default:** Before the model reads tool or search output, reduce it to what the task needs, keep errors and edges, and mark every cap, cut or estimate in the text. A reduced view keeps a pointer to the full raw output, which the agent can fetch. Retrieved memory takes the form [decision: "What form is memory kept in, and what is the authority?"] chooses for the task; that decision governs memory hits.
**Why:** Agents and model verifiers repeat whatever scope or certainty tool text claims; a language server returned a third of the references with nothing marking it partial. The raw CI log was among the worst contexts at the highest cost, yet a very lossy cut made the model confidently wrong.
**Changes when:** The reducer can drop the deciding line: keep a reducer only if the agent's next action matches under raw and reduced input, otherwise pass raw text.

## Open
- Cross-reference changed 2026-11-26 for the revised agent-memory/4 (sources/owner/2026-11-26-walkthrough-agent-memory-4-evidence-and-use.md): memory hits are no longer limited to raw excerpts here, in the Default and the check's memory clauses; the earlier audit does not cover the changed text. Re-audit of that change pending (audit open); owner adoption of this decision's policy is still pending.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-26: memory-hit sentence aligned with the revised agent-memory/4; audit passes -> open for that change only.
- 2026-11-26: the check's two memory-hit clauses aligned with the revised agent-memory/4; nothing else changed; audit stays open.
