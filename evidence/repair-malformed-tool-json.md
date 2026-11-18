---
name: Repair malformed JSON tool arguments before validation
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Repair malformed JSON tool arguments with a heuristic repairer before schema validation; valid JSON passes untouched, and normal validation and retries still apply.

## Sources
- sources/repos/pydantic__pydantic-ai.md: repair_tool_arguments capability; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
