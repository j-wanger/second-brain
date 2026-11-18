---
name: Tool dispatch absorbs the model's small mistakes
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
At dispatch, suggest close names for an unknown tool, normalize camelCase parameters, return the cached result for an identical call in the same turn, and return schema errors as a list asking the model to fix them.

## Sources
- sources/repos/opendev-to__opendev.md: tools-core registry/execution.rs (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
