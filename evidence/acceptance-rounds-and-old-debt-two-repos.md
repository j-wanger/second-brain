---
name: On two repos, whole-tree gating flagged old debt and the classifier only false notes
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On two production repos, one agent change took seven rounds over a day and a half, a comparable one two rounds in a day; the classifier gave only false notes, and whole-tree gating flagged old debt (827 findings).

## Sources
- sources/repos/smixs__code-quality.md: skills/acceptance/SKILL.md; September 2026, an anecdotal comparison of two changes with no controls; 21 old failing tests in the other repo

## History
- 2026-11-18 b156: created from the code-quality repo study
