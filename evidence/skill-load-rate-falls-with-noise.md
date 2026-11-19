---
name: Agents load offered skills less as the pool gets noisier
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
One agent loaded any skill in 62% of runs with curated skills, 44% with retrieved plus curated, 16% with retrieved only; 49% of curated runs loaded every curated skill, 31% with distractors.

## Sources
- notes/items/arxiv-org-abs-2604-04323.md: Claude; a second model loaded far more often but did no better

## History
- 2026-11-16 b30: created from the skills-in-the-wild benchmark
- 2026-11-19 b169: moved from keep-loaded-context-small to separate-retrieval-from-use (consolidation): whether the skill was loaded at all; already on separate-retrieval-from-use
- 2026-11-19 f-b169: verifier b169 (log 22764): restored to keep-loaded-context-small (evidence-), kept on separate-retrieval-from-use: the listed pool's makeup changes whether on-request skills are fetched, the absorbed fetch condition
