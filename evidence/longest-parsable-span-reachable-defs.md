---
name: Cut model code to the longest parsable span and reachable definitions
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Sanitize generated code in code: take the longest span of lines that parses, then keep only the imports and definitions reachable from the entry point in a dependency graph built from the syntax tree.

## Sources
- sources/repos/evalplus__evalplus.md: evalplus/sanitize.py, tree-sitter definitions and get_function_dependency

## History
- 2026-11-17 b124: created from the EvalPlus repo study
