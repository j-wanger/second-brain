---
name: Repair malformed JSON tool arguments before validation
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Repair malformed JSON tool arguments with a heuristic repairer before schema validation; valid JSON passes untouched, and normal validation and retries still apply.

## Sources
- sources/repos/pydantic__pydantic-ai.md: repair_tool_arguments capability; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
- 2026-11-18 f-b150: verifier b150 (log 20031): moved from tool-interface-is-context to answers-code-reads-go-through-typed-tools, beside validate-tool-args-return-errors; repairing malformed argument JSON is harness parsing of model output, not text the agent reads; statement unchanged
