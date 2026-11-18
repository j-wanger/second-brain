---
name: Switch agent modes without rewriting the prompt prefix
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Switch agent modes without rewriting the prompt prefix: register tools once with fixed schemas, append each mode change as a hidden versioned contract message, and block disallowed tools at execution time while their schemas stay visible.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-plan-mode mode-contract.ts and README; stable schemas keep a cache-eligible prefix but cannot guarantee a hit

## History
- 2026-11-18 b143: created from the pi-extensions repo study
