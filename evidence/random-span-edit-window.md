---
name: Mutate one random 64-128 line span of one file
kind: technique
attached_to:
  - {to: generation-unit-size-matters, as: technique}
---
Let each mutation edit only a random 64-128 line span of one random file, marked with edit tags and shown with 200 lines of context on each side plus the commit's linter output.

## Sources
- sources/repos/BillHuang2001__evogit.md: python-impl/evogit/api.py and the web prompt; unmeasured

## History
- 2026-11-17 b89: created from the evogit repo note
