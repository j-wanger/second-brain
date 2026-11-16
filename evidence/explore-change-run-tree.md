---
name: Index a run as a tree of state changes
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Tag each step "explore" (reads, no state change) or "change" (writes, installs, edits). A change step becomes a child of the step before it; an explore step stays under the current state. Two regexes classify, with an optional model fallback.

## Sources
- notes/items/arxiv-org-abs-2604-11641.md: CodeTracer tree_builder.py and classification.py; output is a plain tree.md

## History
- 2026-11-16 b17: created from CodeTracer
