---
name: "Record the tokens a model saw when the request is made"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Record the exact token IDs the model saw and produced at request time. Re-tokenizing the transcript later is not equivalent, and compaction erases prompts that turns actually saw.

## Sources
- sources/repos/cooperbench__CooperBench.md: the model wrapper captures token IDs at request time for distillation and token-level fine-tuning, since BPE is non-injective and tool-call serialization can differ (design rationale, unmeasured)
- sources/repos/harbor-framework__harbor.md: the trajectory format stores prompt and completion token IDs to avoid retokenization drift in RL training, and counts cached tokens as a subset of all prompt tokens (unmeasured)

## History
- 2026-11-18 c: demoted from idea capture-training-tokens-at-request: 'Applied to agent trajectories kept for token-level training: record the exact token IDs' treats the transcript as a derived view ('re-tokenizing... is not equivalent') and keeps the origin, a specific way to keep derived data 'checkable against its origin'.
