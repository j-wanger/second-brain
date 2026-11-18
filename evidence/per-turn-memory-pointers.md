---
name: Inject a few pointers per turn, not memory content
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
On each turn, resolve the entities named to memory pages and inject at most 3 pointers (name, slug, one-line synopsis), telling the agent to open the page before relying on details; skip pointers the turn already names.

## Sources
- notes/items/gh-garrytan-gbrain.md: retrieval reflex, DEFAULT_MAX_POINTERS = 3; unmeasured

## History
- 2026-11-16 b60: created from gbrain
