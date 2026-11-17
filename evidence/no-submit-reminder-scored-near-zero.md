---
name: Without a submission reminder, frontier models scored near zero
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On code localization with a plain bash scaffold, GPT-5 and Sonnet 4.5 scored near zero without a submission reminder, running out of turns without submitting; with it, Sonnet 4.5 reached 82.0 file and 61.8 function F1.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: prompt-sensitivity section; other models on other harnesses may not fail this badly

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
