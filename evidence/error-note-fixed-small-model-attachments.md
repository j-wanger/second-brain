---
name: A note in a tool's error text fixed what its description could not
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Labelling an attachment in the request and adding a 'user attached this' note to the file tool's not-found error took a 4B model from 9 failed of 25 runs to 0 of 30; editing the tool description changed nothing.

## Sources
- sources/repos/eous__turnstone-memory.md: 8 of 10 runs still opened with the file tool after the description edit; 5-10 runs per case, reported in a memory note, other models already correct

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
