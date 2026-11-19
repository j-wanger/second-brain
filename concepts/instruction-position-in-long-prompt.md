---
name: Where an instruction sits in a long prompt changes compliance
aliases: [instruction placement, tail addendum ignored]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations: []
---
Where an instruction sits in a long prompt changes whether a model follows it. An addition appended after long reference text can be ignored; place it with the instructions, before that text.

## Implementations
- sources/repos/cvikasreddy__reason-less-verify-more-code.md: an addendum at the tail of the system prompt was observed to be ignored by a budget model, so addenda go inside the instructions block before the long policy (a code comment, unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: per-turn guidance sits before the current-request header, because trailing it pushed the request off the prompt's recency edge and the model answered an older question (observed, unmeasured)

## History
- 2026-11-17 b120: created from the Reason Less, Verify More code repo; no idea states that an instruction's position within the prompt changes compliance
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
