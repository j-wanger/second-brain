---
status: dropped
dropped_why: "verifier b89, log 13317: a rival of defer-tool-definitions-to-search, which already states agent search by description with core tools loaded; held there as a Sources line"
name: Expose search, schema and call meta-tools instead of every tool
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Expose three meta-tools instead of every tool: search by description returning opaque IDs, get one tool's full schema, and call by ID with arguments validated against that schema. Configured core tools always come ahead of ranked hits.

## Sources
- sources/repos/BerriAI__litellm.md: mcp_server/tool_search.py; keyword fallback without an embedding model; must mirror the normal flow's access checks

## History
- 2026-11-17 b89: created from the litellm repo note
- 2026-11-17 f-b89: dropped (verifier b89, log 13317): held instead as a Sources line on defer-tool-definitions-to-search
