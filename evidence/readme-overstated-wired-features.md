---
name: A tool's README claimed features its code never wired in
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Reading a model-based mutation tool's code showed README-claimed features (syntax-tree context, per-block mutant caps) never reached generation, and an uninitialised counter likely ends the run on the first unexpected exit code.

## Sources
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter, read not run; the crash path is inferred

## History
- 2026-11-17 b70: created from Mutahunter
