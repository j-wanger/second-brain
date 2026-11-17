---
name: A supervisor outside each session restarts crashes and stops idle finished sessions
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Run each agent session as its own process under a supervisor that restarts it when it exits unexpectedly, stops a finished unattached one after about an hour, and resumes it from the transcript after a recent shutdown.

## Sources
- notes/items/code-claude-com-docs-en-agent-view.md: under 48 hours after shutdown a session shows failed and resumes; over 48 hours it shows stopped

## History
- 2026-11-16 b43: created from the Claude Code agent view docs
