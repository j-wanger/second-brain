---
name: Map requirements to existing entry points, then audit each hand-written line
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Before writing, map each requirement to an existing library entry point, or "not provided" after a search. Afterwards, name the library call that replaces each function, loop, branch and check written; done when every remaining line has a reason.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: library_use_inst.md implementer prompt

## History
- 2026-11-16 b52: created from LibraryDesignBench
