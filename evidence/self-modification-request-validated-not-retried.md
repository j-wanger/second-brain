---
name: Agent self-modification requests are validated, approved and never auto-retried
kind: technique
attached_to:
  - {to: agent-drafts-own-boundary-change, as: technique}
---
An agent asks to install packages or add servers through an approval request; package names must match strict patterns, at most 20 per request, and a denied request must not be retried automatically but explained to the user.

## Sources
- sources/repos/nanocoai__nanoclaw.md: mcp-tools/self-mod.ts and approvals/agent.md; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
