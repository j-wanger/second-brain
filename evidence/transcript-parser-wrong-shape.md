---
name: A transcript parser expected tool fields where the real format nests them
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Read in code, a handoff builder's transcript parser expects tool fields at the top level of each line, while the real transcript nests tool calls inside message content, so its handoffs likely capture few tools, files or errors.

## Sources
- notes/items/gh-parcadei-continuous-claude.md: transcript-parser.ts; inferred from code, not run

## History
- 2026-11-16 b60: created from the Continuous Claude repo study
