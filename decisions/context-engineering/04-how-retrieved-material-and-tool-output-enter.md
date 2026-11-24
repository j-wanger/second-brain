---
id: context-engineering/4
theme: context-engineering
question: How retrieved material and tool output enter
status: proposed
ideas:
- keep-own-reasoning-in-turn-history
- label-each-text-with-its-role
- model-history-changed-only-where-content-enters
- reading-is-a-stage
- reduce-bulky-input-before-the-model-reads-it
- represent-prompt-data-for-the-model
- shortened-context-keeps-next-action
- stop-search-when-evidence-suffices
- tool-interface-is-context
- tool-output-states-its-limits
- vary-repeated-context
---
**Default:** Admit material in this order. Search only for a missing required fact; polishing wording, adding examples or citing nonessential detail does not justify another search [[stop-search-when-evidence-suffices]]. Read retrieved items as their own stage, which may answer "nothing relevant" [[reading-is-a-stage]]. Reduce bulky input (logs, arrays, pages) to what the task needs before the model reads it, keeping errors and edges [[reduce-bulky-input-before-the-model-reads-it]]; the raw record stays the authority that derived text points back to [[derived-knowledge-checkable-against-origin]]. Change content only where it enters, never history the model already saw [[model-history-changed-only-where-content-enters]], and keep a reasoning model's earlier reasoning where its format expects it [[keep-own-reasoning-in-turn-history]]. Tool text states its own limits: caps, partial pages, estimates, namespaces [[tool-output-states-its-limits]]. Tool interfaces and prompt data are written for the model and tuned on held-out tasks [[tool-interface-is-context]] [[represent-prompt-data-for-the-model]].
**Why:** Agents and model verifiers repeat whatever scope or certainty the text claims; a language server returned a third of the references with nothing marking it partial [[language-server-silently-partial]]. The raw log was among the worst contexts, at the highest cost [[raw-ci-log-scored-worst]], and a retrieved summary of a related task scored below no context at all [[context-reuse-selection-mattered]].
**Changes when:** The reducer can drop the deciding line. A lossy log reducer gave confident errors where the raw log gave none [[lossy-reducer-confident-errors]]; accept a reducer only if the agent's next action matches under raw and reduced input [[shortened-context-keeps-next-action]].

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 4; ideas placed by the principles dry run (review/principles/)
