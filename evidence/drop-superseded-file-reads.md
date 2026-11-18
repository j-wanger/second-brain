---
name: Replace a file read with a marker once it goes stale
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Replace a file read in context with a marker once that file is edited later (stale) or read again (superseded).

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: read_lifecycle.py; its gain is stale-reads-dominate-read-bytes
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: SICA builds context as a view of its event bus; file opens and edits older than the last consolidation become a notice pointing to the live file viewer
- sources/repos/headroomlabs-ai__headroom.md: read_lifecycle.py replaces stale and superseded reads with markers plus retrieval hashes; fresh reads never touched

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-17 b99: Sources line from the SICA repo study
- 2026-11-17 b130: Sources line from the headroom repo study
