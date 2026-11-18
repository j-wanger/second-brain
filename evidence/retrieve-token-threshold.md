---
name: A trained retrieve token gates retrieval
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Train the model to emit a retrieve token after the local context, with its loss added to the completion loss; at inference, retrieve only when that token's probability exceeds a threshold (0.2; 0.15 for functions).

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Section 3.2; needs fine-tuning; thresholds tuned on the evaluation tasks
- sources/repos/amazon-science__Repoformer.md: eval_vllm_repoformer.py compares the softmax probability of the special token with a retrieval threshold

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
- 2026-11-17 b113: Sources line from the Repoformer repository; statement unchanged
