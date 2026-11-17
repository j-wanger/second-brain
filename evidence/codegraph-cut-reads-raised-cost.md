---
name: A retrieval tool cut redundant reads yet raised cost
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
A code-graph retrieval tool cut subsumed reads 75-84% but raised total cost 8-28% in four of eight settings: long output, cheap subagents dropped out, and weaker models used it on top of grep.

## Sources
- notes/items/arxiv-org-abs-2609-30725.md: Table 3; most fix cells ran once

## History
- 2026-11-16 b52: created from the cost-inefficient behaviours paper
