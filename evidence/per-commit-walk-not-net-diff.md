---
name: Walk every pushed commit, not the net diff
aliases: [per-commit leak walk]
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A leak check walks every commit in the pushed range and reads each blob from the commit, not the working tree. A net remote..local diff misses a secret added and removed inside the range, which still ships in history.

## Sources
- notes/items/gh-evilmartians-lefthook-issues-1612.md: proposed against the issue's own net-diff fix; the walking scanner keeps leaks a later commit deletes (unmeasured)

## History
- 2026-11-16 b9: created from lefthook #1612
- 2026-11-16 b65: Sources line from the agent pull-request security-debt paper
- 2026-11-17 f-b65: Sources line removed (verifier b65, log 10029): the line recorded the note's check of the project's own scanner; the paper says nothing about commit walking
