---
name: A fifth of verifier runs gave no verdict
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
  - {to: check-the-scoring-instrument, as: evidence+}
---
Across 154 production verifier runs, 20% gave no verdict, mostly because the run hit its step cap while still calling tools; some models wrote the verdict as text instead of calling the verdict tool.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: evals/verifier-verdict/README.md; only the tool payload had been read
- sources/repos/kodustech__kodus-ai.md: force-text-finalize.policy.ts; 16 of 24 sampled died on the final step still calling tools, and fail-open kept those candidates

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-18 b136: Sources line added from the kodus-ai repo study
