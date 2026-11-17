---
name: Flag recreated functions by matching shape, ignoring names and literals
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Match each new function against the existing module by node-kind shape only, ignoring names and literals; a hit suggests the agent recreated something that exists. Small functions collide, so set a size floor and measure false positives.

## Sources
- notes/items/gh-ast-grep-ast-grep.md: ast-grep signature strictness (strictness.rs); the duplicate check is the note's proposal (unmeasured)

## History
- 2026-11-16 b56: created from ast-grep
