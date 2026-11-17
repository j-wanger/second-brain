---
name: Most excess consumer code traced to the library's design
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
An audit of 810 excess-code cells blamed the library in 82%, mostly hard-coded policy with no parameter and multi-step wiring the library left unpackaged.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: one LLM auditor, unchecked by humans

## History
- 2026-11-16 b52: created from LibraryDesignBench
