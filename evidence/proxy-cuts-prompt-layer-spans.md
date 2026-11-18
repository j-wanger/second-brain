---
name: Ablate a closed harness's prompt by cutting mapped spans
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To ablate a closed harness's built-in prompt, have a proxy cut one layer's mapped byte spans from every request. Two coders from different model families label the spans, and disagreements settle toward never removing plumbing.

## Sources
- sources/repos/garrytan__g-harness-evals.md: harnesses/ablation/README.md and runner/proxy/ablate.ts

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
