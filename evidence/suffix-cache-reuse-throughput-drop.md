---
name: Suffix cache reuse lowered throughput under high concurrency
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence-}
---
Reusing cached spans after model context edits lowered serving throughput at concurrency 32, from 1.34 to 0.92 requests per second for Qwen3.6-27B, though it saved prefill compute at matched accuracy.

## Sources
- sources/repos/facebookresearch__context-language-models.md: stated limit of the suffix cache reuse evaluation; three seeds, one model per stack

## History
- 2026-11-17 f-b125: created (verifier b125, log 17335): the measured throughput cost is a limit the source states, kept as its own evidence- beside suffix-cache-reuse-matched-accuracy
