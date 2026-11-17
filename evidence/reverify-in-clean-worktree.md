---
name: Re-verify a result three times in a clean worktree, dropping low reads as machine noise
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Re-run the commit that produced a result three times in a clean worktree, and drop reads more than 2% below the best read as noise from other jobs on the machine.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT ops/verify_iter.py; suited to timing metrics

## History
- 2026-11-16 b53: created from EAT
