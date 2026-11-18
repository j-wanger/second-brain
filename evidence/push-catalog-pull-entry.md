---
name: Push a one-line catalog of memory, pull entries by id
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inject a catalog holding each memory entry's id and one authored brief line (at most 300 characters, up to 100 entries, most recently edited first); the agent pulls a full entry by id. Editing an entry moves it up.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: mwm_core/wm_tools.py push and pull channels; order by last git commit time; the catalog carries existence and outline, never the knowledge itself

## History
- 2026-11-17 b96: created from the Hermit repo's memory tools
