---
name: Agent harnesses answer bad tool calls very differently
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Across agent harnesses, replies to bad tool calls differed: one never set is_error but listed every real tool, two set is_error but named no real tool, and one marked world errors as success.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/tool-discipline/README.md; 132 trials from three internal runs; calls cluster in 2 tasks

## History
- 2026-11-17 f-b126: created (verifier b126 missed item): the batch stored only the invented-tool count from item 18
