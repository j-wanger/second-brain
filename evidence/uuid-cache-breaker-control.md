---
name: Break the prompt cache on purpose with a random token to get a no-cache control
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
To measure what caching saves, insert a random UUID into the prompt where reuse should stop: at the start for no cache, after the system prompt, or after each tool result; let entries expire between conditions.

## Sources
- notes/items/arxiv-org-abs-2601-06007.md: Sec. 3.2-3.3; four conditions, warmup calls, over 24 hours between modes

## History
- 2026-11-16 b67: created from Don't Break the Cache
