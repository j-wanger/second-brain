---
name: A fifth of verifier runs gave no verdict
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
  - {to: size-the-step-cap, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: no-silent-failure, as: evidence+}
---
Across 154 production verifier runs, 20% gave no verdict, mostly because the run hit its step cap while still calling tools; some models wrote the verdict as text instead of calling the verdict tool.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: evals/verifier-verdict/README.md; only the tool payload had been read

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-18 b136: Sources line added from the kodus-ai repo study
- 2026-11-18 f-b136: kodustech__kodus-ai line removed (verifier b136, log 18665): the b39 note line already holds the same 154-run capture
- 2026-11-19 b169: moved from check-the-scoring-instrument to size-the-step-cap (consolidation): no verdict mostly because runs hit the step cap
- 2026-11-19 f-b169: verifier b169 (log 22770): restored to check-the-scoring-instrument (evidence+), kept on size-the-step-cap: a fifth of verifier runs silently ungraded is the graded-fraction invariant that idea names
- 2026-11-19 b173: attached to no-silent-failure as evidence+ (owner cost-of-error decision); existing attachments kept
