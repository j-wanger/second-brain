---
name: A good-or-bad diff judge counts an unreadable answer as bad
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Show a judge the diff with linter or compiler output before and after, and accept only the answer good or bad; any other reply counts as bad, and the change is kept only on good.

## Sources
- sources/repos/BillHuang2001__evogit.md: experiments/evogit_web_prompt.py and api.py
- conflicts with: good-substring-judge-accepts-not-good

## History
- 2026-11-17 b89: created from the evogit repo note
- 2026-11-17 f-b89: verifier b89 (log 13328): conflicts-with line added; good-substring-judge-accepts-not-good shows the same EvoGit judge's parsing counted 'not good' as good, against 'any other reply counts as bad'
