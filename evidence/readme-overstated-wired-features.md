---
name: A tool's README claimed features its code never wired in
status: dropped
kind: finding
attached_to:
---
Reading a model-based mutation tool's code showed README-claimed features (syntax-tree context, per-block mutant caps) never reached generation, and an uninitialised counter likely ends the run on the first unexpected exit code.

## Sources
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter, read not run; the crash path is inferred

## History
- 2026-11-17 b70: created from Mutahunter
- 2026-11-17 f-b70: detached from grade-by-world-evidence and dropped (verifier b70, log 10866): a third-party tool's README diverging from its code is not a grader trusting an agent's report, and the crash path is inferred
