---
name: An opaque compaction checkpoint carried across models but not providers
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: mixed}
---
An opaque server-side compaction checkpoint replayed on a second model of the same backend recalled an assistant-only fact; injected into another provider it failed with HTTP 400 until the original model summarized it to plaintext.

## Sources
- sources/repos/narumiruna__pi-extensions.md: model-switch and provider-switch validation docs; one backend and model pair, synthetic content, single live chain; the plaintext transfer is lossy

## History
- 2026-11-18 b143: created from the pi-extensions repo study
- 2026-11-18 x: attached both for and against persist-state-before-context-loss; now one mixed attachment (owner ruling: mixed type)
