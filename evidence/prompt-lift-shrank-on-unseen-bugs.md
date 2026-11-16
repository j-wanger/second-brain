---
name: An evolved prompt's lift shrank, or reversed, on unseen bugs
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
An evolved bug-fix prompt rose from 0.55 to 0.92 on 20 training bugs but from 0.65 to 0.85 on 9 unseen bugs; an earlier run trained on 3 bugs overfit and fell on hold-out, 0.92 to 0.81.

## Sources
- notes/items/gh-twaldin-hone.md: hone v1 writeup, Claude Haiku 4.5, 3 samples each, no significance test; the note treats it as anecdote

## History
- 2026-11-16 b24: created from hone
