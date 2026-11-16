---
name: Split a shared failure against a known-good reference
kind: technique
attached_to:
  - {to: small-shards-localize-failures, as: technique}
---
When parallel agents all hit the same failure, build a random part with a known-good reference tool and the rest with the system under test, then narrow failures, so each agent fixes a different file.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: on the kernel, all 16 agents hit one bug and overwrote each other's fixes until parts were compiled with GCC

## History
- 2026-11-16 b32: created from the C compiler post
