---
name: Comparing converted datasets side by side found conversion defects
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
A manual audit comparing each converted trajectory dataset with three similar ones found real conversion defects, such as a dropped system prompt.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: the repo's cross-dataset consistency audit

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
- 2026-11-18 b144: Sources line added from the Agent Data Protocol repo audit
- 2026-11-18 f-b144: neulab__agent-data-protocol line removed (verifier b144, log 19426): the paper-note line already cites this repository's consistency audit; a paper and its own repo, or a second study of one repository, is not a second source
