---
name: Ask for mutants by a list of real bug families
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Prompt a model for mutants from a list of real bug families (logic, output, method call, failure injection, data handling, boundaries, concurrency, security), each recorded with function, family, description, line, original and mutated line, to widen beyond operator mutants.

## Sources
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter's mutator prompt; unmeasured, and model mutants are often equivalent or out of scope

## History
- 2026-11-17 b70: created from Mutahunter
