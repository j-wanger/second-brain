---
name: Track a finding across revisions with a scored matching ladder
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Require the same rule, then score candidate matches: exact line text 1.0, similar text 0.92, same message with similar text 0.84, a context fingerprint 0.75, same message nearby 0.62. Count 0.60 or more as the same finding, matched greedily one-to-one.

## Sources
- notes/items/arxiv-org-abs-2603-28592.md: src/metrics/issue_survival.py with git log --follow; 84.8% accuracy on 99 labelled issues

## History
- 2026-11-17 b74: created from the AI commit debt study (2603.28592)
