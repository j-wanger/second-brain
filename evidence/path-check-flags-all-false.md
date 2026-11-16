---
name: Regex checks that named paths exist flagged only false positives
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A curator's check that paths and scripts named in an instruction file exist flagged 15 paths and 5 scripts, all false positives. A similar checker run on another repository gave 9 path problems, all false positives.

## Sources
- notes/items/gh-githubnext-gh-cao-issues-1578.md: the first count from the curator's own issue; the second the note author's run, with no exceptions list

## History
- 2026-11-16 b36: created from the AGENTS.md curator issue
