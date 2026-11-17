---
name: Model-injected bug sets held many unparsable and self-naming bugs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
In model-injected bug sets such as DebugBench, more than half the Python items did not parse, and some named the bug in a variable or comment; models asked to rewrite a program often returned it unchanged.

## Sources
- notes/items/arxiv-org-abs-2606-29088.md: MegaBugFix intent section, as the authors report it; DebugBench plants syntax bugs on purpose, which may account for part of it
- conflicts with: llm-planted-bugs-mostly-valid

## History
- 2026-11-17 b70: created from MegaBugFix
