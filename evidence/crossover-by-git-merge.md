---
name: Cross two variants by git merge and keep it only if it beats both parents
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Cross two variants as a git merge of their commits, resolving each conflict hunk by a random ours-or-theirs choice; the merge survives only if the judge rates it better than both parents.

## Sources
- sources/repos/BillHuang2001__evogit.md: python-impl/evogit/api.py and evogit_algorithm.py; unmeasured

## History
- 2026-11-17 b89: created from the evogit repo note
