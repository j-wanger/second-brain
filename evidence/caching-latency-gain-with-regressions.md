---
name: Caching sped first tokens but slowed some setups that cached content never reused
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
Prompt caching improved time to first token 6-31%, but some setups regressed (GPT-4o full context -8.8%, Gemini excluding tool results -2.9%), which the authors attribute to cache writes for dynamic content never reused.

## Sources
- notes/items/arxiv-org-abs-2601-06007.md: latency swings with server load, as the authors admit

## History
- 2026-11-16 b67: created from Don't Break the Cache
