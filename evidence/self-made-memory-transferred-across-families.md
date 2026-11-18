---
name: Memory generated with one model family helped agents of other families
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence-}
---
On AppWorld, all nine generator-by-agent pairs across three model families gained from the generated memory; GPT-5.4-mini gained +16.8 from another family's memory against +15.9 from its own.

## Sources
- sources/repos/illuin-tech__daedalus.md: blog post; one agent's gain from its own memory was within error
- conflicts with: cross-model-memory-dropped-more

## History
- 2026-11-17 b132: created from the DAEDALUS repository
