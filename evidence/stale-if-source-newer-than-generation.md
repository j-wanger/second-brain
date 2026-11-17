---
name: Mark a generated page stale when a declared source changed after it
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Give each generated page used as agent context a list of the source paths it was built from; mark it stale if any of them changed after the manifest's generation time or no longer exists.

## Sources
- sources/repos/Agile-V__agentic_agile_v.md: src/agilev/wiki/freshness.py, by modification time

## History
- 2026-11-17 b86: created from the Agile-V repo note
