---
name: Pin side inputs of a computed result to a named commit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
When a result computed from commits also reads side inputs such as attribute files, point those inputs at a named commit, so the result depends only on hashed commits and not on the checkout.

## Sources
- notes/items/git-scm-com-docs-git-merge-tree.md: one argument, --attr-source=<main parent>; merge-tree with --attr-source needs git 2.43 or later
- notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md: the selection base is picked by ancestry-ordered revision IDs and recorded, so any selection is reproducible

## History
- 2026-11-16 b11: created from the git merge-tree study
- 2026-11-16 f-b11: project status dropped from the Sources line (verifier b11: the git floor and build status describe a project); only the git 2.43 requirement kept
- 2026-11-16 b40: Sources line from Stripe's selective test execution post
