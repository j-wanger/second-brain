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
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: the generator prompt requires the constraint to describe every externally observable behaviour its test verifies, without implementation guidance
- sources/repos/cooperbench__CooperBench.md: dataset/SPEC_AUDIT.md: could a strong reasoner given only the spec and repo derive every hidden assertion; state arbitrary choices as contracts and reject wording that leaks the reference

## History
- 2026-11-16 b17: created from Terminal-Bench 2.0
- 2026-11-16 b27: Sources line from the CooperBench repo
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
