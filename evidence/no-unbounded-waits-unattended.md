---
name: An unattended harness puts a deadline on every wait
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Give every wait a deadline (first byte, idle stream, progress) and cap retries with backoff. Deny questions to the absent user at once, as a tool result saying what to do instead; an overlong shell command becomes a background job.

## Sources
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero, src/engine.cpp and src/tools.cpp; idle stream 90 s, progress 600 s, at most 10 retries, shell timeout 120 s by default; unmeasured

## History
- 2026-11-16 b24: created from Prospero
