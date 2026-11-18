---
name: Models driven through a text tool shim stayed under 41%
status: dropped
dropped_why: "verifier b109 (log 15564): with no native-calling arm, an absolute ceiling shows no difference between typed and text-parsed calls, and the file bundles an unrelated context-length observation"
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
In one harness's open-model benchmark, no model run through a text-parsing tool shim, used for models without native tool calling, passed 41% success; a 2048-token default context proved too small for most interactive agent tasks.

## Sources
- sources/repos/aaif-goose__goose.md: 2025 benchmark blog post; no native-calling arm on the same models, so the shim and model strength are confounded

## History
- 2026-11-17 b109: created from the goose repo study
- 2026-11-17 f-b109: dropped (verifier b109, log 15564): an absolute score with no baseline cannot support typed-over-text calls (verifier b104 log 14929); the shim and model strength are confounded
