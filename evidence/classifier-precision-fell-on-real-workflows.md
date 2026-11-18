---
name: A test-tampering classifier lost precision on real workflows
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A classifier question for textual test tampering reached precision of only about 0.65 over whole real workflows, lower than on a curated sample, because real diffs hold fewer true positives.

## Sources
- sources/repos/smixs__code-quality.md: skills/code-quality/references/limits.md; no sample size or curated-sample precision given

## History
- 2026-11-18 b156: created from the code-quality repo study
