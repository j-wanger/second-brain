---
name: Tier the claims an agent may make by its coverage evidence
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Give agent prompts claim tiers: a scout makes no absence, all-or-none or completeness claims; a verifier checks index coverage for every cited path before any negative claim; an auditor needs bounded scope and full pagination.

## Sources
- notes/items/gh-deusdata-codebase-memory-mcp.md: src/cli/agent_profiles.c; a clean coverage result "means no recorded gap, not proof of completeness"; prompt text, unmeasured
- sources/repos/DeusData__codebase-memory-mcp.md: server-side allowlists list 8 scout tools where the README says seven

## History
- 2026-11-17 b84: created from codebase-memory-mcp
- 2026-11-17 b91: Sources line added, from the codebase-memory-mcp repository
