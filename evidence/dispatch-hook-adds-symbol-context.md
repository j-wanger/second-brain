---
name: A dispatch hook adds code context for named symbols
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
A pre-tool hook on sub-agent dispatch picks code-analysis layers by intent patterns, fetches context for up to 3 symbols named in the prompt, and rewrites the sub-agent's prompt with it.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: tldr-context-inject.ts; skipped when the prompt already carries that context (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
