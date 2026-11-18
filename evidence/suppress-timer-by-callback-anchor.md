---
name: Suppress one background call by matching its timer callback text
kind: technique
attached_to:
  - {to: edit-upstream-text-only-at-exact-anchors, as: technique}
---
To disable one background model call in a closed, compiled agent, wrap the global setTimeout, match each callback's source text against anchor strings, and return an inert never-firing handle. A miss passes through silently, so check the effect.

## Sources
- sources/repos/gist__flamerix.md: a ~70-line preload wraps setTimeout and matches two anchor strings; on an update that breaks the anchors the summaries silently return

## History
- 2026-11-17 b128: created from the repo study of the agent_summary gist
