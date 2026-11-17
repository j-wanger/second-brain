---
name: A one-line flake-history rule matched a learned flake classifier
kind: finding
attached_to:
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
On one Chromium CI tester, the rule "flaked at least once before" alone scored 99.8% precision and 87.8% recall on flaky failures, close to a learned classifier's 99.2% and 98.9%.

## Sources
- notes/items/arxiv-org-abs-2302-10594.md: Section 1 dummy baseline against RQ1 Table 4; rerun outcome is the label

## History
- 2026-11-16 b65: created from the arXiv version of the Chromium flaky-versus-fault study
