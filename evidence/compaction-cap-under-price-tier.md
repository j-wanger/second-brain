---
name: Cap the compaction trigger below a price tier
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Trigger compaction at 0.8 of the context window but never above 225_000 tokens, a cap set to stay below a provider's long-context price tier (above 272k input tokens), so cost, not capacity, sets the trigger.

## Sources
- sources/repos/aaif-goose__goose.md: crates/goose/src/context_mgmt/mod.rs and goose-context-management lib.rs; unmeasured

## History
- 2026-11-17 b109: created from the goose repo study
