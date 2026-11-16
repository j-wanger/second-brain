---
name: Check instruction and tests against each other both ways
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Before admitting a task, check that every tested behaviour is in the instruction and every instructed behaviour is tested.

## Sources
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0 runs this as an LLM check tool; its binding checks are oracle runs and CI
- notes/items/gh-cooperbench-cooperbench.md: SPEC_AUDIT.md: each hidden assertion a strong reasoner could not derive from the spec is arbitrary (state it in the spec as a contract) or derivable (change nothing); a statement that names reference internals leaks

## History
- 2026-11-16 b17: created from Terminal-Bench 2.0
- 2026-11-16 b27: Sources line from the CooperBench repo
