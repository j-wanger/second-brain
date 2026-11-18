---
name: Sort tool definitions so a process restart does not bust the cache
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Sort the tools array by name and JSON Schema keys recursively, since SDKs that build tools from sets or hash-ordered dicts shuffle them per process; skip it when a tool carries a cache marker or for subscription traffic.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: tool_def_normalize.rs; reordering a subscription client's bytes can look like cache evasion; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
