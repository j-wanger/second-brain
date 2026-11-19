---
name: Let the agent pull runtime status rather than pushing it at intervals
aliases: [pull beats push for status, time-left tool]
kind: pattern
parent: memory-timing-schedule
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: state-budget-standing-each-cycle, type: contrasts, why: "both give the agent its runtime standing; this one pulls it on request, that one pushes a budget line every cycle"}
  - {to: scaffolding-expires-with-the-model, type: supports, why: "fixed-interval reminders are the kind of aid that can constrain a strong model"}
---
Applied to runtime status such as time left and hardware use: give the agent a tool it calls when it wants it, rather than pushing reminders at fixed intervals. In one study the pulled tool helped and fixed pushes hurt.

## Implementations
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: a minimal ML-engineering harness adds a system tool reporting hardware, utilization and time left; pushed time nudges at fixed shares of the budget were tested as an alternative
- sources/repos/abundant-ai__swe-marathon.md: every long-horizon task ships a timer script the agent can call for its remaining wall-clock time (unmeasured)
- sources/repos/fitchmultz__pi-posthorse.md: a per-request prompt section says not to guess remaining context from response-token limits and to call the context-remaining tool before acting on context limits (unmeasured)

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper; memory-timing-schedule covers when memory acts, not runtime status
- 2026-11-16 f-fix-b59: contrasts relation to the new state-budget-standing-each-cycle (verifier fix-b59, log 9721); statement unchanged
- 2026-11-17 b110: refined with the swe-marathon repo study; statement unchanged
- 2026-11-17 b125: refined with the Posthorse repo study; statement unchanged
