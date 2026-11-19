---
name: Keep refactoring apart from fixes
aliases: [no quality target on a fix pass, refactor in its own change]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: supports, why: "a fix pass does not repair eroded structure, so structure needs its own tracked change"}
  - {to: small-shards-localize-failures, type: overlaps, why: "shared: both split a change by part; differs: this splits by kind of work, refactor against fix, not to localize a failure"}
---
Keep refactoring in its own change and give a fix pass no code-quality target; an agent fix pass left structure unchanged at the median and worsened it more often than it improved it.

## Implementations
- notes/items/arxiv-org-abs-2610-21914.md: the CodeHealth study's authors recommend keeping refactoring in its own change and giving a fix pass no code-quality target, after batch fixes degraded health more than improved it (unmeasured as a rule)
- sources/repos/temporalio__sdk-python.md: AGENTS.md tells agents to avoid broad refactors, style churn or unrelated cleanups in behaviour changes, and to run targeted tests while iterating (unmeasured)

## History
- 2026-11-17 f-b64: created (verifier b64, log 9907): b64's store_gap said no idea states that a fix pass should carry no quality objective, which makes the outcome new; the CodeHealth line moved here from small-shards-localize-failures and batch-fix-degraded-health-more attached
- 2026-11-18 f-b158: verifier b158 (log 21035): temporalio sdk-python AGENTS.md line moved here from flag-unrequested-changes; statement unchanged
