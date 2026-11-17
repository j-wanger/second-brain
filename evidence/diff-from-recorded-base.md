---
name: "Diff an agent's work against its recorded start commit, new files included"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Record the commit an agent's worktree starts from, then mark untracked files with git add -N before diffing against that commit, so new files count and the diff shows exactly what the agent changed.

## Sources
- notes/items/gh-smtg-ai-claude-squad.md: session/git/diff.go; baseCommitSHA recorded at worktree creation; unmeasured

## History
- 2026-11-16 b69: created from Claude Squad
