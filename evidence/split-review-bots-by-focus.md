---
name: "Split two review bots by focus over one shared guide"
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
When two model reviewers run on each change, point both at one canonical review guide and give each primary depth on different checks, such as correctness and conventions versus security and performance; neither repeats what linters enforce.

## Sources
- sources/repos/pnpm__pnpm.md: .coderabbit.yaml instructions; the split is meant to avoid duplicate comments; unmeasured

## History
- 2026-11-18 b149: created from the pnpm repo study
