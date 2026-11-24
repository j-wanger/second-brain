---
name: "Forcing a tool call made an eval canary produce the failure it tested for"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Forcing tool_choice "required" in an eval's tool-call canary made one model build return a tool-calls finish reason with an empty call list, while natural tool choice succeeded 3/3: the probe manufactured the failure.

## Sources
- sources/repos/eous__turnstone-memory.md: one model build, 3 natural-choice trials; an observation in a memory note

## History
- 2026-11-23 b177: created from turnstone-memory note item 44 (measurement lens)
