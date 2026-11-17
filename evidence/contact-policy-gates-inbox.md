---
name: Let each agent gate who may message it
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Let each agent set a contact policy (open, auto, contacts_only, block_all) for who may message it; others request contact first, so the agent controls what enters its inbox.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: contacts.rs; unmeasured

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
