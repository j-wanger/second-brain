---
name: Judge calls were input-dominated; 2 of 203 replies were invalid JSON
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
In one accessibility judge pipeline, 203 model judge calls used 17,102,567 prompt tokens against 31,083 output tokens; 201 responses verified valid and 2 were invalid JSON.

## Sources
- sources/repos/gasper60ti__flow-a11y.md: README.md; single run; the reported 0 unresolvable references follows partly from alias rewriting (see canonicalizer-hid-unresolved-citations)

## History
- 2026-11-17 b126: created from the flow-a11y repo study
