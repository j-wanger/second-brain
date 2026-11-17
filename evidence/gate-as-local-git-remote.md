---
name: Make the push gate a local git remote the agent pushes to
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Gate pushes through a local bare remote whose post-receive hook runs the checks in a disposable worktree, with core.hookspath pinned so subprocesses cannot disable it; the branch reaches the real remote only after every step passes.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes internal/gate/gate.go

## History
- 2026-11-16 b62: created, from the no-mistakes repo
