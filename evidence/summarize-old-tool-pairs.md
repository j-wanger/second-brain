---
name: Replace the oldest tool call pairs with one-line summaries
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Once old tool calls pass a cutoff that scales with the context limit, replace the oldest 10 call-and-response pairs each with a one-line model summary; never summarize the current turn's calls.

## Sources
- sources/repos/aaif-goose__goose.md: context_mgmt/mod.rs, cutoff 3 x limit / 20_000 clamped to 10-500; unmeasured

## History
- 2026-11-17 b109: created from the goose repo study
