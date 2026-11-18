---
name: "Interpret model-written code; never evaluate it"
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
  - {to: bound-guard-cost-on-hostile-input, as: technique}
---
Never eval model-written answers: parse them, whitelist the grammar and interpret the tree, in a pool of 4 child processes with a 2 s kill per evaluation, a 10 s task budget and a 256 MB heap.

## Sources
- sources/repos/pooriaarab__benchmark-test-weakening.md: src/sandbox.ts with acorn; replaced an in-process evaluator; unmeasured as a defense beyond the hostile-load test

## History
- 2026-11-18 b149: created from the benchmark-test-weakening repo study
