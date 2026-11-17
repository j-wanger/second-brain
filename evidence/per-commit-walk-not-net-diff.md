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
- notes/items/arxiv-org-abs-2607-12428.md: the note confirms walking every commit from the merge base to the tip, since a secret removed in a later commit still ships in history

## History
- 2026-11-16 b9: created from lefthook #1612
- 2026-11-16 b65: Sources line from the agent pull-request security-debt paper
