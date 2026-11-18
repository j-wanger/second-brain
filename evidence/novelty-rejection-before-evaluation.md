---
name: Reject near-duplicate candidates before paying to evaluate them
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Embed each new candidate's mutable code and compare it by cosine similarity with programs on its island; above a threshold, reject and resample (up to 3 attempts), optionally asking a model judge first. The filter runs before evaluation.

## Sources
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve novelty_judge.py; the paper's threshold is 0.95, the repo default 0.99
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: adapted from ShinkaEvolve, off by default; an LLM judge decides above cosine 0.99
- notes/items/gh-sakanaai-shinkaevolve.md: the repo: errors default to rejection; the note prefers an exact genotype hash for discrete variants
- sources/repos/SakanaAI__ShinkaEvolve.md: above the cosine threshold a model judge answers NOVEL or NOT_NOVEL, ignoring trivial differences; rejected candidates are resampled
- sources/repos/algorithmicsuperintelligence__openevolve.md: the repo study: the model judge is asked only at cosine similarity 0.99 or above and told to ignore renames and formatting

## History
- 2026-11-16 b16: created from ShinkaEvolve
- 2026-11-16 b20: Sources line from OpenEvolve
- 2026-11-16 b23: Sources line from the ShinkaEvolve repo; statement unchanged
- 2026-11-17 b105: Sources line from the ShinkaEvolve repo study; statement unchanged
- 2026-11-17 b111: Sources line from the OpenEvolve repo study; statement unchanged
