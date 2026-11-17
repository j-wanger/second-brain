---
name: The highest-recall reviewer's comments mostly matched no labelled bug
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
The highest-recall AI reviewer posted 289 line comments on 50 PRs, of which 197 matched no labelled bug.

## Sources
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: unmatched comments may include real bugs missing from the ground truth

## History
- 2026-11-16 b48: created from Tenki's per-bug reviewer benchmark
