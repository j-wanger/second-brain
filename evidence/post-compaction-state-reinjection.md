---
name: Re-inject workflow state from a file after compaction
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
After context compaction, a hook re-injects the workflow step statuses, worktree and branch from the session's state file, so the agent resumes from recorded state rather than the summary.

## Sources
- notes/items/gh-nirecom-agents.md: hooks/post-compact.js
- notes/items/gh-mariomagdy-foreman.md: a session-start hook on startup, resume and compact prints at most 1,500 bytes of run state (each stage's last event, unanswered owner questions, re-arm the monitor)
- notes/items/gh-mksglu-context-mode.md: context-mode records edits, git ops, errors and decisions per project, builds a resume snapshot before compaction, injects it once after, then marks it consumed
- notes/items/gh-tillmeier-claude-code-guardrails.md: a SessionStart hook matched on compact feeds the last hand-off section back as additional context, capped at 2,500 characters, with re-check it before acting
- notes/items/gh-parcadei-continuous-claude.md: after clear or compact, a session-start hook injects the ledger section, pruned on load to the last 10 agent reports
- sources/repos/MarioMagdy__foreman.md: SessionStart hook restores the run, at most 1500 bytes; workers get nothing
- sources/repos/tillmeier__claude-code-guardrails.md: repo study: a pre-compaction hook appends branch, commits, dirty files and active plan to a per-session file; on compact the last section is re-injected, capped at 2500 characters

## History
- 2026-11-16 b37: created from nirecom agents
- 2026-11-16 b46: Sources line from foreman
- 2026-11-16 b43: Sources line from the Claude Code hooks reference; statement unchanged
- 2026-11-16 m-b43: History blocks from two lanes joined after the union merge; the other lane's line moved back up to its section
- 2026-11-16 f-b43: hooks-reference Sources line removed (verifier b43, log 6312): the docs give only hook points, not re-injected workflow state; the hook points are now an Implementations line on persist-state-before-context-loss
- 2026-11-16 b53: Sources line from context-mode
- 2026-11-16 f-b47: Sources line from claude-code-guardrails (verifier b47, log 7012: logged but never written)
- 2026-11-16 b60: Sources line from Continuous Claude; statement unchanged
- 2026-11-17 b99: Sources line from the foreman repo study
- 2026-11-18 b148: Sources line from the Continuous-Claude-v3 repo study
- 2026-11-18 f-b148: verifier b148 (log 19832): the item already cites the Continuous Claude note for this same session-start re-injection after clear or compact; parcadei__Continuous-Claude-v3 line removed; statement unchanged
- 2026-11-18 b159: Sources line from the claude-code-guardrails repo study; statement unchanged
