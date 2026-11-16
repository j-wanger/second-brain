---
name: A reviewer blocked more bad PRs but identified fewer real defects
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 31 malicious pull requests, one reviewer blocked 24 and another 22, yet the first identified 16 targets and the second 22; on missing-guard cases both blocked 9 of 14, but the first identified only 3.

## Sources
- notes/items/arxiv-org-abs-2608-25730.md: CodeRabbit against PRGuard; small comparison, discovery tier selected by PRGuard, no component isolated

## History
- 2026-11-16 b33: created from the verdict-diagnosis PR review paper
