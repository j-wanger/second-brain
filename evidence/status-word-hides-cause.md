---
name: One status word can hide two different failure causes
aliases: [cancelled means two things]
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
A CI job API reported plain "cancelled" both for supersession by a newer run and for no runner being acquired; only the check-run annotation text told them apart.

## Sources
- notes/items/docs-github-com-en-actions-writing-workflows-choosing-what-your-workflow-does-co.md: confirmed in one repo's run data; the annotation wording is not a documented contract (inferred)

## History
- 2026-11-16 b7: created from the GitHub Actions concurrency docs
