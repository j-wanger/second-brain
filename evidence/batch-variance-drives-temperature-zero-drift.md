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
