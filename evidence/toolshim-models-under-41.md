---
name: Models driven through a text tool shim stayed under 41%
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
In one harness's open-model benchmark, no model run through a text-parsing tool shim, used for models without native tool calling, passed 41% success; a 2048-token default context proved too small for most interactive agent tasks.

## Sources
- sources/repos/aaif-goose__goose.md: 2025 benchmark blog post; no native-calling arm on the same models, so the shim and model strength are confounded

## History
- 2026-11-17 b109: created from the goose repo study
