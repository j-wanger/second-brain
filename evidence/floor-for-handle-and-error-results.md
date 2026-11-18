---
name: Keep a floor for results carrying handles or errors when dropping output
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When tool output must be dropped, give results that carry handles or errors a floor (2048 characters, head and tail beyond); for the rest say the call ran and its output was dropped, never that it may have run.

## Sources
- sources/repos/eous__turnstone-memory.md: the memory says fabricating uncertainty is as dishonest as fabricating success, since the harness holds the receipt

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
