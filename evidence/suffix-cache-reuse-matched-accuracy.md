---
name: Suffix cache reuse kept accuracy at lower prefill compute
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
Reusing cached spans after context edits matched standard serving at 65.5% of its prefix-reuse FLOPs (accuracy 60.6% vs 59.0%); on a second server over 830 questions it cut FLOPs 24.7% and time 12.5% at equal accuracy.

## Sources
- sources/repos/facebookresearch__context-language-models.md: SGLang and vLLM on BrowseComp-Plus, three seeds, one model per stack; at concurrency 32 throughput dropped (1.34 vs 0.92 req/s)

## History
- 2026-11-17 b125: created from the Context Language Models repo study
- 2026-11-17 f-b125: the concurrency-32 throughput drop is now its own evidence- finding, suffix-cache-reuse-throughput-drop (verifier b125, log 17335)
