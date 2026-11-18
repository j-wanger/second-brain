---
name: Batch-invariant kernels made 1000 temperature-0 completions identical
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Serving Qwen3-8B with vLLM at temperature 0, 1000 identical 100-token requests gave 18 unique completions; with batch-invariant kernels through an upstream patch, all gave one.

## Sources
- sources/repos/thinking-machines-lab__batch_invariant_ops.md: README proof of concept; one model, one prompt, one run of 1000 concurrent requests; test_batch_invariance.py compares a batch-size-1 matmul with a sliced full-batch one (read, not run)

## History
- 2026-11-18 f-b159: created (verifier b159, log 21206): split out of batch-variance-drives-temperature-zero-drift, whose 80-unique, token-103 numbers come from Qwen3-235B in the post and which this repo's Qwen3-8B run cannot support
