---
name: Count form and run failures apart from capability failures
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Log output-form failures and did-not-run failures as their own counts beside the capability score, so a variant that only fixes format or run errors cannot pose as a capability gain.

## Sources
- notes/items/gh-infini-ai-lab-hermit.md: the note's inferred lesson from the answer-form result; unmeasured
- notes/items/arxiv-org-abs-2607-21656.md: record a parse method (tag, codeblock, full) on each run and report format failures apart from logic failures; fenced drafts had been scored as logic failures

## History
- 2026-11-16 b21: created from Hermit
- 2026-11-17 b84: Sources line from the cross-model code review paper
