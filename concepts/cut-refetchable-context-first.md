---
name: When context must shrink, cut what can be fetched again
aliases: [prune tool output, keep intent]
kind: principle
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: model-history-changed-only-where-content-enters, type: contrasts, why: "this one trims old tool output the model already saw; that one says shrink content only where it enters and never trim history afterwards"}
---
Applied to shrinking history: cut tool output first, since it is bulky and can be fetched again, and keep user text and the model's reasoning, which carry intent and logic that are harder for the model to recover once lost.

## Implementations
- sources/repos/google-gemini__gemini-cli.md: Gemini CLI's tool-output masking targets function responses and preserves user text, model reasoning and multimodal parts, exempting high-signal tools such as skill activation and ask-user (unmeasured)

## History
- 2026-11-17 b129: created from the Gemini CLI repo study; no idea covered which part of history to cut first
- 2026-11-17 b132: pruning-reads-cheaper-than-compaction (evidence+) attached from the dokimi repository; statement unchanged
- 2026-11-17 f-b129: statement reworded to the source's strength (verifier b129, log 17829): the source calls intent and logic harder to recover, not unrecoverable
