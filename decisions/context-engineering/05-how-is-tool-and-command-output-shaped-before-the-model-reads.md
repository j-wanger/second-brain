---
id: context-engineering/5
theme: context-engineering
question: How is tool and command output shaped before the model reads it?
principle: Before the model reads tool or search output, reduce it to what the task needs, keep errors and edges, and mark every cap, cut or estimate in the text.
check: 'Run one tool call whose output exceeds the cap, one that fails, and one memory search with a long hit. Met: the oversized output arrives reduced with an in-text marker naming what was cut and how to fetch the rest, the failure''s error text survives the reduction, any partial result or estimate is labelled as such, and the memory hit arrives as raw excerpts, not a summary. Partial: output is capped but unmarked, or marked but errors are dropped. Gap: unbounded raw output reaches the model, truncation is silent, or retrieved memory is replaced by a model summary.'
status: proposed
ideas:
- reduce-bulky-input-before-the-model-reads-it
- tool-output-states-its-limits
- shortened-context-keeps-next-action
loose:
- tool-interface-is-context
from:
- context-engineering/6
audit: passes
---
**Default:** Before the model reads tool or search output, reduce it to what the task needs, keep errors and edges, and mark every cap, cut or estimate in the text. A reduced view keeps a pointer to the full raw output, which the agent can fetch. Retrieved memory is only clipped to bounded raw excerpts, never swapped for a summary, as [decision: "What form is memory kept in, and what is the authority?"] requires; that decision governs memory hits.
**Why:** Agents and model verifiers repeat whatever scope or certainty tool text claims; a language server returned a third of the references with nothing marking it partial. The raw CI log was among the worst contexts at the highest cost, yet a very lossy cut made the model confidently wrong.
**Changes when:** The reducer can drop the deciding line: keep a reducer only if the agent's next action matches under raw and reduced input, otherwise pass raw text.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
