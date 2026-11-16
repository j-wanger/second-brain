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
