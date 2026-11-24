---
url: https://www.anthropic.com/research/estimating-productivity-gains
title: "Estimating AI productivity gains from Claude conversations"
publisher: "Anthropic"
published: "2025-11-25"
fetched: 2026-11-24
source_type: engineering-blog
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Estimating AI productivity gains from Claude conversations (Anthropic, 2025-11-25).

## Items

### 1. technique: Anthropic estimated time saved across one hundred thousand real conversations by having Claude rate transcripts; validated on JIRA tickets, Claude reached ρ=0.44 against actual times versus ρ=0.50 for human developers' own estimates.
url: https://www.anthropic.com/research/estimating-productivity-gains
> Across one hundred thousand real world conversations, Claude estimates that AI reduces task completion time by 80%.
> We use Claude to evaluate anonymized Claude.ai transcripts to estimate the productivity impact of AI.
> Human developers themselves achieved ρ=0.50 Spearman correlation with actual times
> Claude Sonnet 4.5 achieved ρ=0.44 and r_log=0.46
> we can’t account for additional time humans spend on tasks outside of their conversations with Claude
> we lack real-world data to validate the estimates that Claude provides.
limits: Validation covers estimating task duration from a ticket title and description, not with-tool versus without-tool time; no randomized arm; time spent outside the chat is not counted; Claude.ai conversations only. The authors say they lack real-world data to validate the estimates.
decision: evaluation/8 (condition): Condition on 'randomized timing': at population scale, model-estimated time from deployed transcripts, checked against real durations, is used where an RCT cannot reach; it gives an upper-bound reading only.
