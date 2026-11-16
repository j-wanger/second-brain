---
type: problem
name: self-improvement stalls
---
When an agent improves its own harness, prompts or code by keeping only the best variant so far, the search locks onto its first good strategy, spends its evaluation budget on weak candidates, and stops improving.

## Ideas that would sit under it
- search-from-an-archive
- archive-beats-greedy-search (evidence)
- staged-evaluation (technique: cheap screen before full scoring)
- best-of-archive-climbs-on-noise, placebo-arm, cheap-baselines-before-crediting-search (the converse failure: apparent improvement that is noise or an obvious fix)

## Verifier b6 (2026-11-16)

A real gap, but the sentence builds in a contested cause (greedy search stalls) and a second failure (evaluation budget). Suggested neutral wording: a search over an agent's own harness yields little real gain, or reports noise or an obvious fix as gain. Owner decides.
