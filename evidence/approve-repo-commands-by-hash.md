---
name: Approve repository-supplied commands by hash
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Commands a repository supplies, such as lifecycle hooks and project-local tool servers, run only after the user approves them; the approval is stored as a hash, so a changed command needs approval again.

## Sources
- sources/repos/agent-of-empires__agent-of-empires.md: Agent of Empires stores repo trust decisions globally as hooks and server hashes (unmeasured)

## History
- 2026-11-17 b111: created from the Agent of Empires repo study
