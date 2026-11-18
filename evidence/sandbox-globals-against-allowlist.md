---
name: "Test a sandbox's globals against a reviewed allowlist"
kind: technique
attached_to:
  - {to: guard-survives-runtime-change, as: technique}
---
Remove dynamic-code globals such as eval, Function and fetch, and seal the constructor slots on function prototypes; a test checks the remaining globals against a reviewed allowlist, so a runtime upgrade that adds one fails the build.

## Sources
- sources/repos/fallow-rs__fallow.md: crates/mcp/src/tools/code_mode.rs and docs/reference/mcp-internals.md; the removal stays a denylist, the test catches what it misses (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
