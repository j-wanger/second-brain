---
name: Let a local scorer route when confident and a model classify the rest
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A sub-millisecond local scorer routes a request when it has signal; prompts where nothing fires go to a model classifier, not the cheapest default. A classifier timeout opens a 30-second circuit that falls back to the local scorer.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router README and config.py; around half of general traffic scores zero

## History
- 2026-11-17 b89: created from the litellm repo note
