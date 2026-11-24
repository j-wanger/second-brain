---
name: An automated fix is worth something only if it arrives before the person acts
aliases: [repair latency budget, late fix is worthless, time to next edit]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "both judge an agent by more than correctness: that one by cost, this one by whether it arrives in time to be used"}
---
An automated fix or answer for a person has value only if it arrives before they start doing the work themselves. Measure how soon they act after the trigger, and keep the agent's latency under it.

## Implementations
- notes/items/arxiv-org-abs-2610-07289.md: a repair agent for pre-submit test failures, budgeted against the time from failure notice to the developer's next edit
- sources/web/cognition-com-blog-swe-grep.md: Cognition holds its search subagent to a 5-second flow window, estimating the chance of breaking flow rises about 10% each second, and trains it to issue up to 8 parallel calls per turn in at most 4 turns (estimate; the window is called arbitrary)

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper; no idea covered the latency bound on an agent's value (closest wasted-model-calls)
- 2026-11-24 b183: completion-acceptance-fell-with-latency (evidence+) attached from Meta's CodeCompose paper; refined with Cognition's SWE-grep post (latency target); statement unchanged
