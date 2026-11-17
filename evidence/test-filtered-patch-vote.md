---
name: Filter patches by regression and reproduction tests, then vote
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Select among sampled patches by keeping those with fewest regression failures, then those passing the reproduction test, then a majority vote over syntax-normalized patches.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: rerank.py majority_voting
- notes/items/gh-openautocoder-agentless.md: repo study: patches are parsed and unparsed with comments and docstrings stripped before the vote; ties go to the first patch, and with no reproduction pass it falls back to regression-only voting

- sources/repos/IBM__Issue-Test-Localizer.md: src/patch_selection_multi.py: most regression passes first, then a reproduction test verified to fail on the clean repo, then the most frequent whitespace-normalized patch
- sources/repos/OpenAutoCoder__Agentless.md: rerank.py falls back from regression and reproduction passes to regression-only, then all patches
## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
- 2026-11-17 b95: Sources line from the Issue-Test-Localizer repo study
- 2026-11-17 b100: Sources line from the Agentless repo study (sources/repos)
