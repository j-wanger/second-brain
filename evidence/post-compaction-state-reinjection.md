---
name: Re-inject workflow state from a file after compaction
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
After context compaction, a hook re-injects the workflow step statuses, worktree and branch from the session's state file, so the agent resumes from recorded state rather than the summary.

## Sources
- notes/items/gh-nirecom-agents.md: hooks/post-compact.js

## History
- 2026-11-16 b37: created from nirecom agents
