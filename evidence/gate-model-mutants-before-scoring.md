---
name: Deterministic gates between a model-proposed mutant and its score
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before scoring a model-proposed mutant, require a green baseline, check that its stated original line matches the line actually there, parse the result, and run it under a timeout, classifying by exit code.

## Sources
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter runs the baseline, parse and timeout gates but skips the original-line match, which the note adds
- sources/repos/codeintegrity-ai__mutahunter.md: requires passing tests on unmodified code, rejects mutants that fail a tree-sitter parse, runs each under a 30-second timeout and restores the original; no original-line match

## History
- 2026-11-17 b70: created from Mutahunter
- 2026-11-17 b119: Sources line from the Mutahunter repo; statement unchanged
