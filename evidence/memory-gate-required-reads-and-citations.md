---
name: A memory release gate passed once full reads and citations were required
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
A conversation-memory release gate passed 24 of 24 behaviour runs (two clients, 4 cases, 3 runs each) once history answers had to read full messages and cite them; earlier runs treated search snippets as source reads and omitted citations.

## Sources
- sources/repos/kenn-io__agentsview.md: docs/internal agent-memory verification; synthetic local archive with lexical fallback only, and the earlier failures were diagnostics, not a controlled comparison

## History
- 2026-11-17 b134: created from the agentsview repo study
