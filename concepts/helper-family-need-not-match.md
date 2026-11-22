---
name: A helper model need not share the main model's family
aliases: [cross-family pairing, summarizer-debugger pairing]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: small-model-for-narrow-helpers, type: overlaps, why: "shared: choosing the model behind a helper role; differs: that one sizes the helper, this one finds family matching buys nothing"}
---
A helper whose output feeds a main model, such as a summarizer feeding a debugger, need not come from the main model's family. Pick the pairing by measured result, not by family.

## Implementations
- sources/repos/eyuansu62__LogDx.md: LogDx pairs summarizers and diagnosers across families and finds no same-family advantage (see cross-family-summary-no-worse)

## History
- 2026-11-17 f-fix-b127: created (verifier fix-b127, log 18044, taking verifier b124's second option for log 17298): the summarizer-debugger family-pairing result has no helper set against the main model doing the job itself, so it does not bear on helper size
- 2026-11-22 b176: self-made-memory-transferred-across-families attached as evidence+: second independent source sources/repos/illuin-tech__daedalus.md (second-source pass)
