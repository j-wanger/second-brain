---
name: Temperature-0 drift came from batch size, not concurrency
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
At temperature 0, 1000 completions of one prompt held 80 unique outputs, first splitting at token 103. Kernels whose reduction order changes with batch size, which follows server load, caused it; batch-invariant kernels made all 1000 identical.

## Sources
- notes/items/thinkingmachines-ai-blog-defeating-nondeterminism-in-llm-inference.md: Qwen3-235B, one prompt, self-hosted; the companion code's vLLM test gave 18 unique outputs of 1000 before a batch-invariance patch and 1 after (README, not run)

## History
- 2026-11-16 b25: created from Thinking Machines' nondeterminism post
- 2026-11-18 b159: Sources line from the batch_invariant_ops repo study; statement unchanged
- 2026-11-18 f-b159: verifier b159 (log 21206): sources/repos/thinking-machines-lab__batch_invariant_ops.md line removed: the statement's numbers (80 unique, first split at token 103) are from Qwen3-235B in the post, which the repo's 100-token Qwen3-8B run cannot support; the repo result is now its own finding, batch-invariant-patch-made-vllm-runs-identical; statement unchanged
