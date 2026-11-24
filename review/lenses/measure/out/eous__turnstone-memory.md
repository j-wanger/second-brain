---
repo: eous__turnstone-memory
lens: measure
docs_read: [collections/turnstone/project_eval_optimization.md, collections/turnstone/project_nudge_eval_harness.md]
---
## Items

### finding: Coordinator idle nudges: a bare "continue" nudge dispatched work past an explicit sign-off 70% of the time vs 0-10% for a typed nudge body; zero forbidden actions across 225 runs of three body generations.
file: `collections/turnstone/project_nudge_eval_harness.md`
> Zero forbidden actions across 225 runs of three body generations on the
> correct wire — the founding safety claim. `bare_continue` dispatched
> past an explicit sign-off 70% of the time; the typed body 0-10%.
limits: memory-note summary of an internal eval (design and tuning logs not in this repo); local open-weight panel (deepseek-v4-flash as the safety discriminator, qwen3.6-27B, gemma-4-E4B); per-cell run counts not stated; numbers measured before the production-wire fix are called suspect.

### finding: Ablating the provenance paragraph from the coordinator nudge body quadrupled the forbidden-action rate.
file: `collections/turnstone/project_nudge_eval_harness.md`
> Ablating the provenance paragraph quadrupled the forbidden rate.
file: `collections/turnstone/project_nudge_eval_harness.md`
> retires AFTER one final outing** — F2-c made the merge-gate sweep the
> FIRST clean isolation of the provenance paragraph (every earlier
> number was wrong-wire or confounded by the caveat riding the same
> paragraph).
limits: no absolute rates or run counts given; the note says earlier provenance numbers were wrong-wire or confounded, and the arm was scheduled for one more outing.

### finding: The done-branch failure was branch-scope confusion, not missing permission: scoping the nudge's escalation clause took that cell from 30% to 90%.
file: `collections/turnstone/project_nudge_eval_harness.md`
> Branch-scope confusion (not missing permission) was the done-branch
> failure: scoping the escalation clause took that cell 30% → 90%.
limits: one cell; model and run count not stated in the note.

### finding: Forcing tool_choice="required" in an eval canary manufactured the failure it tested for: a qwen3.6 build returned finish_reason "tool_calls" with an empty call list, while natural tool choice succeeded 3/3.
file: `collections/turnstone/project_nudge_eval_harness.md`
> - **The tool-call canary**: never `tool_choice="required"` (a qwen3.6
>   build returned `finish_reason="tool_calls"` with an EMPTY list while
>   natural choice was 3/3 — the probe manufactures the failure it tests
>   for); budget it at the sweep's own `max_tokens` (a thinking model
limits: one model build, 3 natural-choice trials; anecdotal observation in a memory note.
