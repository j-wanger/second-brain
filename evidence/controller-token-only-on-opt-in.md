---
name: Give an agent orchestrator tools only on opt-in, with a run-scoped token
kind: technique
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: technique}
---
Expose the orchestrator's own control tools to an agent only when its run opts into read or manage access (off by default), using a token scoped to that run, kind, workspace and owner; untrusted review workers get no credential.

## Sources
- sources/repos/jonwiggins__optio.md: agent-environment-service.ts and docs/controller-mcp.md (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
