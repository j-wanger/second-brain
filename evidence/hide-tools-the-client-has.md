---
name: Per-client config hides a tool server's duplicates of the client's own tools
kind: technique
attached_to:
  - {to: consolidate-tools-by-task, as: technique}
---
Keep a configuration per client that decides which of a tool server's tools are exposed and what prompt is added, hiding its own read, grep and shell tools where the client already has them.

## Sources
- notes/items/gh-oraios-serena.md: contexts/*.yml (unmeasured)

## History
- 2026-11-16 b53: created from Serena
