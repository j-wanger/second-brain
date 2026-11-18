---
name: Each query result says available, empty or unavailable
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Every query result carries availability metadata: available (ran, returned rows), empty (ran against present evidence, matched nothing) or unavailable (could not run, such as a missing source), with a diagnostic saying why.

## Sources
- sources/repos/githubnext__gh-cao.md: docs/agent-analysis.md; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
