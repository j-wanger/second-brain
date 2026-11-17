---
name: A config-defined hook was silently ignored on an older git
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
On Apple Git 2.50.1, a config-defined pre-push hook that exits 1 was ignored and the push succeeded with exit 0, with no error; the hook-list command did not exist there.

## Sources
- notes/items/github-blog-open-source-git-highlights-from-git-2-54.md: one scratch-repo test on one git version; config hooks arrived in Git 2.54

## History
- 2026-11-16 b66: created from the Git 2.54 config-hooks study
