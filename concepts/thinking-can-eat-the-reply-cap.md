---
name: A thinking model can spend its whole reply cap on reasoning
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations: []
---
A thinking model can spend its whole output-token cap on reasoning and return empty content, most easily on small calls with a tight cap. For short structured calls, turn thinking off.

## Implementations
- sources/repos/anjilab__agent-handoff-debt.md: the handoff summarizer turns thinking off for small JSON summarization calls to Qwen, since reasoning can use up the cap and leave empty content (unmeasured)
- sources/repos/cai-jianfeng__compact-bench.md: compact-bench sets its summarizer cap to 16384 tokens rather than 6144, since thinking models spend output budget on reasoning first and a small cap can leave the summary empty (unmeasured)

## History
- 2026-11-17 b113: created from the Handoff Debt repository; thinking-model-empty-at-reply-cap (evidence+) attached
- 2026-11-17 b117: refined with the compact-bench repo; statement unchanged
- 2026-11-17 b133: reasoning-filled-65k-budget-every-pr (evidence+) attached from the code-review-benchmarks repo study; statement unchanged
