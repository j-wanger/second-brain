---
name: Narrow from repo tree to file skeletons to full code
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Localize in steps: rank files from a tree listing, then classes and functions from file skeletons (signatures and comments, no bodies), then edit locations from the full code of only those elements.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: section 3.1, compress_file.py
- notes/items/gh-openautocoder-agentless.md: repo study: libcst skeleton keeps signatures and module-level assignments, bodies replaced; a second prompt names irrelevant folders and embedding retrieval adds files; the edit-line step is sampled 4 times
- sources/repos/uiuc-kang-lab__UTBoost.md: UTGenerator/fl/FL.py applies the same skeleton-then-regions narrowing to find where generated tests go; compress_file.py replaces function bodies

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
- 2026-11-17 b100: Sources line from the Agentless repo study (sources/repos)
- 2026-11-17 f-b100: Sources line from the Agentless repo study (sources/repos) removed (verifier b100, log 14493): the b57 line from notes/items/gh-openautocoder-agentless.md already cites the same repository's localization code (logs 14493 and 14494); one design counted once (precedent: verifier b92); statement unchanged
- 2026-11-18 b161: Sources line from the UTBoost repo note
