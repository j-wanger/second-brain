---
name: A one-line flake-history rule matched a learned flake classifier
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On one Chromium CI tester, the rule "flaked at least once before" alone scored 99.8% precision and 87.8% recall on flaky failures, close to a learned classifier's 99.2% and 98.9%.

## Sources
- notes/items/arxiv-org-abs-2302-10594.md: Section 1 dummy baseline against RQ1 Table 4; rerun outcome is the label

## History
- 2026-11-16 b65: created from the arXiv version of the Chromium flaky-versus-fault study
- 2026-11-17 f-b65: moved from trivial-baseline-beside-skewed-scores to deterministic-baseline-first (verifier b65, log 10000): a history rule is a deterministic baseline, not the always-majority answer
