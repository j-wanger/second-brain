---
name: Make self-hosted inference batch-invariant
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Remove load-driven rerun noise: keep each reduction inside one core, use one kernel configuration for every shape, and split attention by a fixed size. It cost 26 s rising to 55 s, or 42 s with a better attention kernel.

## Sources
- notes/items/thinkingmachines-ai-blog-defeating-nondeterminism-in-llm-inference.md: batch_invariant_ops on Qwen3-8B; the matmul runs about 20% slower than cuBLAS; needs self-hosted inference, so hosted-model runs stay draws

## History
- 2026-11-16 b25: created from Thinking Machines' nondeterminism post
