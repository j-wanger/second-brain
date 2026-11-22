---
name: Memory generated with one model family helped agents of other families
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence-}
  - {to: select-changes-with-the-deployed-agent, as: evidence-}
  - {to: helper-family-need-not-match, as: evidence+}
---
On AppWorld, all nine generator-by-agent pairs across three model families gained from the generated memory; GPT-5.4-mini gained +16.8 from another family's memory against +15.9 from its own.

## Sources
- sources/repos/illuin-tech__daedalus.md: blog post; one agent's gain from its own memory was within error
- conflicts with: cross-model-memory-dropped-more

## History
- 2026-11-17 b132: created from the DAEDALUS repository
- 2026-11-18 f-b132: also evidence- on select-changes-with-the-deployed-agent, where the finding it conflicts with, cross-model-memory-dropped-more, is evidence+ (verifier b132, log 18243)
- 2026-11-22 b176: also attached to helper-family-need-not-match as evidence+ (second-source pass: an independent second source for that idea; both verifiers accepted)
