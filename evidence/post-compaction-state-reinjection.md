---
name: Re-inject workflow state from a file after compaction
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
After context compaction, a hook re-injects the workflow step statuses, worktree and branch from the session's state file, so the agent resumes from recorded state rather than the summary.

## Sources
- notes/items/gh-nirecom-agents.md: hooks/post-compact.js
- notes/items/code-claude-com-docs-en-hooks.md: a session-start hook matching compact adds its output to the compacted context, and a pre-compact hook's output (up to 10,000 chars) instructs the summary
- notes/items/gh-mariomagdy-foreman.md: a session-start hook on startup, resume and compact prints at most 1,500 bytes of run state (each stage's last event, unanswered owner questions, re-arm the monitor)

## History
- 2026-11-16 b37: created from nirecom agents
- 2026-11-16 b46: Sources line from foreman
- 2026-11-16 b43: Sources line from the Claude Code hooks reference; statement unchanged
- 2026-11-16 m-b43: History blocks from two lanes joined after the union merge; the other lane's line moved back up to its section
