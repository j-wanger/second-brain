---
name: "When context must shrink, cut what can be fetched again"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cut tool output first, since it is bulky and can be fetched again, and keep user text and the model's reasoning, which carry intent and logic that are harder for the model to recover once lost.

## Sources
- sources/repos/google-gemini__gemini-cli.md: Gemini CLI's tool-output masking targets function responses and preserves user text, model reasoning and multimodal parts, exempting high-signal tools such as skill activation and ask-user (unmeasured)

## History
- 2026-11-18 c: demoted from idea cut-refetchable-context-first: 'Applied to shrinking history: cut tool output first' is one way to carry out 'whatever is loaded into context on every turn stays small'; one source (Gemini CLI).
