---
id: harness-engineering/2
theme: harness-engineering
question: How much of the loop to prescribe, and the unit of work
status: proposed
ideas:
- budget-risk-factors-per-task
- dont-prescribe-the-investigation
- generation-unit-size-matters
- one-unit-per-fresh-session
- refine-callees-before-callers
- seed-the-loop-with-a-draft
loose:
- refine-callees-before-callers
- seed-the-loop-with-a-draft
---
**Default:** constrain what a capable model may touch and check what it returns, not its steps [[dont-prescribe-the-investigation]]; a minimal one-session harness matched elaborate ones [[minimal-ml-harness-matched-elaborate]]. Treat how much one call generates as a design choice to test, not a given [[generation-unit-size-matters]].
**Why:** fixed procedures and role agents can do worse than raw data and tools; a fixed verification harness found fewer planted defects than an agent driving the tools [[harness-delegation-found-fewer-defects]].
**Changes when:** work spans context windows or must be accepted piece by piece; then drive fresh sessions from an outside list of small units [[one-unit-per-fresh-session]] and freeze accepted stages. The open loop is not free: it trailed a heavier scaffold on one benchmark [[minimal-agent-trails-on-swe-bench]] and cost several times the tokens [[long-session-cost-six-times]].

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 2; ideas placed by the principles dry run (review/principles/)
