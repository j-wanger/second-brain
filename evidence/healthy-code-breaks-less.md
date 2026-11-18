---
name: "Healthier code was broken less by medium models' refactoring"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Refactoring edits by medium-size models broke healthier single-file code less often; the two strongest systems tested showed no significant gap, and code health predicted single outcomes poorly.

## Sources
- notes/items/arxiv-org-abs-2601-02200.md: record a deterministic structure score per target module (complexity, nesting depth, parameter counts) and stratify break or holdout results by it (inferred proposal, untested)

## History
- 2026-11-18 c: demoted from idea healthy-code-breaks-less: "Refactoring edits by medium-size models broke healthier single-file code less often" is a measured result, not a rule; it supports passing-code-still-erodes's point that code structure matters beside the pass rate ("Track structure with a deterministic measure").
