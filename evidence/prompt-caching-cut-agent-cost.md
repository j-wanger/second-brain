---
name: Prompt caching cut a long-horizon agent's cost by about a quarter to four fifths
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
In a deep-research agent with a 10,000-token system prompt, provider prompt caching cut cost 79-81% for GPT-5.2, about 78% for Sonnet 4.5, 46-48% for GPT-4o and 28-41% for Gemini 2.5 Pro.

## Sources
- notes/items/arxiv-org-abs-2601-06007.md: Tables 1-2; list-price arithmetic on 2025-era models, 40 sessions per condition; the abstract's summary numbers are loose

## History
- 2026-11-16 b67: created from Don't Break the Cache
- 2026-11-17 f-b67: name corrected (verifier b67, log 10450): the low end in the source is 28%, below a third; statement unchanged
