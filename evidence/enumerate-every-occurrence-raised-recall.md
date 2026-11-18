---
name: Asking a rules agent to report every occurrence raised its recall
kind: finding
attached_to:
  - {to: completeness-query-before-work, as: evidence+}
---
A rules agent's prompt never asked it to enumerate every violation; adding report EVERY occurrence raised occurrence recall from 37% to 82% and line precision from 54% to 72%, on 14 PRs, 3 runs.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/kody-rules/README.md; specificity stayed 100%; measured on an earlier replay engine

## History
- 2026-11-18 b136: created from the kodus-ai repo study
