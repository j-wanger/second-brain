---
name: A bounded wait returns a timeout as an ordinary answer
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A wait on an agent returns a timeout as a normal result (success status, timed out true), clamped to a fixed maximum under waiter caps, and callers loop short waits rather than hold one long one.

## Sources
- notes/items/gh-ark0n-codeman.md: waits clamped to 600 s; read, not run
- notes/items/gh-anthropics-claude-code-issues-100595.md: a bounded foreground wait re-armed as needed, timeout 590 around an until-check sleep loop, instead of backgrounding the wait
- sources/repos/harbor-framework__harbor.md: Terminus-2 gives each keystroke batch a wait, never over 60 seconds, prefers polling, and on timeout says the command may still run

## History
- 2026-11-16 b36: created from Codeman
- 2026-11-16 b65: Sources line from the Claude Code subagent background-stall issue
- 2026-11-17 b130: Sources line from the Harbor repo study
- 2026-11-23 b180: held-open-call-cut-by-client-timeout (evidence+) attached from Reticle (removal lens); statement unchanged
