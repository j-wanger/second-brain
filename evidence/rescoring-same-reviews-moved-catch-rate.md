---
name: Rescoring the same review comments moved a catch rate from 82% to 36%
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
One vendor's benchmark gave its reviewer an 82% catch rate; a second vendor rescored the same comments on the same 50 PRs under its own ground truth and match rule at 31 of 50 PRs and 36% of bugs.

## Sources
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: the two benchmark pages read side by side

## History
- 2026-11-16 b48: created from Tenki's per-bug reviewer benchmark
- 2026-11-19 b169: moved from check-the-scoring-instrument to label-independent-of-compared-systems (consolidation): the same reviews scored 82% under the vendor's own ground truth and 36% under another's
