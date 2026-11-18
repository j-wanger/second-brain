---
type: feature
name: "Parallel extractors ahead of one resolver"
project: second-brain
status: built
implemented_in: ["EXTRACT.md", "extract/", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: precompute-before-the-question, status: met, how: "Extraction for the next round runs while the current round resolves, so each resolver starts from ready files.", check: "scripts/workflows/lanes-ingest.js"}
  - {concept: fan-out-only-for-separable-work, status: met, how: "Extractors split only the separable part, reading notes in chunks of 8; they write no store state, and one resolver per lane decides.", check: "./sb lint --agent"}
  - {concept: share-full-traces-between-agents, status: partial, how: "The resolver gets each note's items, quotes, limits and candidate slugs, not the extractor's reading; it opens the note for new, partial and statement changes.", check: "none"}
  - {concept: quote-bound-judgment, status: partial, how: "Extract quotes must be verbatim, but code checks only the quote the resolver logs; extract files are never checked.", check: "none"}
---
Many extractors read the batch's notes in parallel and write one JSON file per note (items by kind, quotes, limits, candidates); the resolver then decides in order from those files.

## Gaps
- share-full-traces-between-agents: the handoff is a summary; verifiers label resolver misses from it as extraction failures.
- quote-bound-judgment: extract quotes are unchecked by code.

## Wanted demoted ideas
- handoff-keeps-words-loses-force (technique on share-full-traces-between-agents): it names the risk of this handoff, a limit the extractor wrote surviving in words but losing force for the resolver.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
