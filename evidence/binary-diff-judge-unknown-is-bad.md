---
name: A good-or-bad diff judge counts an unreadable answer as bad
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Show a judge the diff with linter or compiler output before and after, and accept only the answer good or bad; any other reply counts as bad, and the change is kept only on good.

## Sources
- sources/repos/BillHuang2001__evogit.md: experiments/evogit_web_prompt.py and api.py

## History
- 2026-11-17 b89: created from the evogit repo note
