---
name: Approve repository-supplied commands by hash
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Commands a repository supplies, such as lifecycle hooks and project-local tool servers, run only after the user approves them; the approval is stored as a hash, so a changed command needs approval again.

## Sources
- sources/repos/agent-of-empires__agent-of-empires.md: Agent of Empires stores repo trust decisions globally as hooks and server hashes (unmeasured)
- sources/repos/yamadashy__repomix.md: a cloned repo's own config is not loaded by default; remembered trust is a sha256 of the config bytes, so a changed config prompts again (unmeasured)

## History
- 2026-11-17 b111: created from the Agent of Empires repo study
- 2026-11-18 f-b164: Sources line from the Repomix repo study, moved from content-keeps-its-trust-tier (verifier b164, log 21724)
