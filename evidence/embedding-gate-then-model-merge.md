---
name: Gate duplicate checks by embedding, then let a model decide the pair
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Deduplicate learned rules in two steps: embedding cosine at 0.85 picks candidate pairs, then a model decides merge or keep, and that decision is remembered per pair so it is not asked again.

## Sources
- notes/items/gh-kayba-ai-agentic-context-engine.md: deduplication module defaults (unmeasured)
- sources/repos/parsaalian__autoe2e.md: AutoE2E deduplicates model-inferred features: vector search takes the top 5 of 50 candidates, a model judges same or different, matches merge into one record and references are repointed (unmeasured)

## History
- 2026-11-16 b31: created from the Agentic Context Engine repo
- 2026-11-17 b134: Sources line from the Agentic Context Engine repo study
- 2026-11-18 f-b134: kayba-ai__agentic-context-engine line removed (verifier b134, log 18445): the same deduplication module of the same repository is cited twice
- 2026-11-18 b148: Sources line from the AutoE2E repo study
