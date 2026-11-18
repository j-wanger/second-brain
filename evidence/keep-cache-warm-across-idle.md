---
name: Nudge an idle session shortly before its prompt cache expires
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
  - {to: warm-cache-only-when-it-pays, as: technique}
---
Send a one-line nudge 5 minutes before the prompt cache expires, only when at least 20_000 tokens are at stake and within 2 hours of the last real prompt, and not for agent-spawned workers by default.

## Sources
- sources/repos/Ark0N__Codeman.md: src/prompt-cache-keepwarm.ts; the nudge's own request refreshes the cache timer

## History
- 2026-11-17 b88: created from the Codeman repo
- 2026-11-17 b122: also attached to warm-cache-only-when-it-pays (new idea from the pi repo note); its token floor and time cap are a fixed form of the same trade
