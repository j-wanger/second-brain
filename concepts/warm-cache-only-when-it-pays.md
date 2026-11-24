---
name: Warm a prompt cache only when the expected saving beats the refresh
aliases: [cache warming, cache keepalive]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: stable-prefix-for-cache, type: supports, why: "a stable prefix decides whether the cache can serve; this decides whether paying to keep it alive through idle time is worth it"}
---
Keeping an idle session's prompt cache alive costs a refresh call, which pays only if a real request arrives before expiry. Send it only when that chance times what a cache hit saves clears a set threshold.

## Implementations
- sources/repos/earendil-works__pi.md: a refresh is sent only above 0.05 dollars expected saving, using a measured 0.15 chance that a real request arrives before expiry (unmeasured threshold)
- sources/repos/giampaolo__psutil.md: prompt caching is off for one-shot per-issue calls, since the 5 minute TTL never survives to the next issue and caching would only pay the write (unmeasured)
- sources/repos/langchain-ai__deepagents.md: an optional idle compaction, off by default, runs at most once per cache window, only in its final 20% and no more than 120 seconds before expiry (unmeasured)
- sources/repos/nicobailon__pi-subagents.md: an option sets a prompt-cache retention tier for child sessions only, so a parent on the 1h tier keeps short-lived children on the cheaper-to-write 5m tier they cannot benefit beyond (unmeasured)
- sources/web/platform-claude-com-docs-en-build-with-claude-prompt-caching.md: Anthropic prices 5-minute cache writes at 1.25 times base input, 1-hour writes at 2 times, reads at 0.1 times, and recommends the 1-hour TTL for prompts reused less often than every 5 minutes but within the hour (vendor guidance)

## History
- 2026-11-17 b122: created from the pi repo note
- 2026-11-17 b127: refined; Implementations line from the psutil repo study; statement unchanged
- 2026-11-18 b137: refined with the deepagents repo study; statement unchanged
- 2026-11-23 b181: refined with the pi-subagents repo study; statement unchanged
- 2026-11-24 b184: refined with Anthropic's prompt-caching docs (a longer-TTL write as an alternative to refreshes); statement unchanged
