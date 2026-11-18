---
name: Agent writes are requests a collector validates before a scoped job applies them
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
The read-only agent requests writes through tools that each append one JSON line; a collector checks every line against per-type schemas and count limits, then separate scoped jobs apply them. A staged mode only previews.

## Sources
- notes/items/gh-github-gh-aw.md: safe outputs (safe_outputs_append.cjs, collect_ndjson_output.cjs); read, not run
- sources/repos/github__gh-aw.md: the repo study: the agent job holds read-only permissions; the collector rejects unexpected types and items past a per-type maximum

## History
- 2026-11-16 b36: created from gh-aw
- 2026-11-17 b128: Sources line from the gh-aw repo study
