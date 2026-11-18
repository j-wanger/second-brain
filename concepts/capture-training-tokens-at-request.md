---
name: Record the tokens a model saw when the request is made
aliases: [token-in token-out capture, request-time token capture]
kind: principle
parent: derived-knowledge-checkable-against-origin
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations: []
status: dropped
demoted_to: capture-training-tokens-at-request
---
Applied to agent trajectories kept for token-level training: record the exact token IDs the model saw and produced at request time. Re-tokenizing the transcript later is not equivalent, and compaction erases prompts that turns actually saw.

## Implementations
- sources/repos/cooperbench__CooperBench.md: the model wrapper captures token IDs at request time for distillation and token-level fine-tuning, since BPE is non-injective and tool-call serialization can differ (design rationale, unmeasured)
- sources/repos/harbor-framework__harbor.md: the trajectory format stores prompt and completion token IDs to avoid retokenization drift in RL training, and counts cached tokens as a subset of all prompt tokens (unmeasured)

## History
- 2026-11-17 b120: created from the CooperBench repo study; a child of derived-knowledge-checkable-against-origin, adding that for training data the origin must be captured at request time because it cannot be rebuilt
- 2026-11-17 b130: refined with the Harbor repo study; statement unchanged
- 2026-11-18 c: demoted to technique capture-training-tokens-at-request on derived-knowledge-checkable-against-origin: 'Applied to agent trajectories kept for token-level training: record the exact token IDs' treats the transcript as a derived view ('re-tokenizing... is not equivalent') and keeps the origin, a specific way to keep derived data 'checkable against its origin'.
