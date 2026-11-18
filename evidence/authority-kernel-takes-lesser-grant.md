---
name: A pure kernel resolves each handoff to the lesser grant
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
A pure function with no GitHub, filesystem or credential access resolves each run's authority: it takes the lesser of requested and policy mode, rejects caps above policy and any child envelope that widens its parent's grant, and refuses further delegation.

## Sources
- sources/repos/githubnext__gh-cao.md: shared/authority.mjs and docs/authority-envelopes.md; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
