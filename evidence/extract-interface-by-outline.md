---
name: Extract the public interface for a test designer with a structural outline
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Give a test designer the module's exported signatures, extracted deterministically by a syntax-tree outline tool, in place of a hand-written interface file; check whether signatures carry default values that leak behaviour.

## Sources
- notes/items/gh-ast-grep-ast-grep.md: ast-grep outline --items exports --view signatures; the note's proposal (unmeasured)

## History
- 2026-11-16 b56: created from ast-grep
