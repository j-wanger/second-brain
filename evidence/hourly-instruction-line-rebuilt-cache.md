---
name: An hourly timestamp line rebuilt the prompt cache
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
A timestamp line in the instructions that changed hourly invalidated the prompt cache once an hour; one replayed request rewrote 146,727 tokens to cache, and on each rebuild the provider dropped accumulated thinking.

## Sources
- sources/repos/pydantic__pydantic-ai.md: TOKEN_COUNTING_AUDIT.md; the same 25-session replay; listed as not fixed

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
