---
url: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
title: "Prompt caching"
publisher: "Anthropic"
published: "unknown"
fetched: 2026-11-24
source_type: docs
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Prompt caching (Anthropic, unknown).

## Items

### 1. instance: Anthropic prices 5-minute cache writes at 1.25 times base input, 1-hour writes at 2 times, reads at 0.1 times, and recommends the 1-hour TTL for prompts reused less often than every 5 minutes but within the hour.
url: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
> Cache write tokens with a 5-minute TTL are 1.25 times the base input tokens price.
> Cache write tokens with a 1-hour TTL are 2 times the base input tokens price.
> Cache read tokens are 0.1 times the base input tokens price
> When you have prompts that are likely used less frequently than every 5 minutes, but more frequently than every hour.
> The cache is refreshed for no additional cost each time the cached content is used.
limits: Vendor pricing and guidance, no measurement; multipliers may change and have per-model exceptions.
decision: harness-engineering/11 (condition): A longer-TTL write is an alternative to keepalive refreshes; the multipliers set when warming beats one 1-hour write for the warm-cache threshold.
