---
name: A sync check rerun after every edit cost half a minute each time
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Keeping committed derived files in sync by rerunning the check after every edit took 27 to 36 seconds per run in a workspace of 2.4k projects.

## Sources
- notes/items/nx-dev-docs-concepts-sync-generators.md: Nx issue 37791, open; other issues report stale daemon code, recompute loops and Docker-only drift

## History
- 2026-11-16 b39: created from the Nx sync generators docs
