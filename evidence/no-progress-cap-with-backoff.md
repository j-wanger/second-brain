---
name: Cap consecutive empty wakes, back off, and skip rechecking unchanged work
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Escalate or stop after a cap of consecutive wakes with no progress, then back off by doubling. A new receipt or changed worktree hash counts as progress; skip the done check while the worktree is unchanged since it failed.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: goal manager.py options no_progress_cap, worktree_progress and worktree_gate; opt-in; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
