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
- sources/repos/da-123-snake__Mutantion-Generation-Study.md: test.py applies each mutant, compiles it, runs the tests under a 500-second timeout and restores the file; no baseline run or original-line check

## History
- 2026-11-17 b70: created from Mutahunter
- 2026-11-17 b121: Sources line from the mutant-generation study repo
- 2026-11-17 b119: Sources line from the Mutahunter repo; statement unchanged
- 2026-11-17 m-b119: merge repair: the union merge split History in two with the b121 Sources line inside it; Sources line moved back under Sources and the two History blocks joined, no line dropped; statement unchanged
