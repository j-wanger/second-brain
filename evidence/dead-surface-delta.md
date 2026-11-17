---
name: Count dead surface by reachability, as a delta against the base
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Walk the whole project from its real entry points and count what is unreachable: new unused files and exports, unlisted dependencies, cycles. Score the change against the base, not raw counts, which punish correct code through dynamic or config-loaded files.

## Sources
- notes/items/gh-webpro-nl-knip.md: knip's module graph and about 200 entry-discovery plugins; does not catch copy-pasted logic; proposed by the note as a grader, not run
- notes/items/gh-sverweij-dependency-cruiser.md: dependency-cruiser module rules flag orphans, modules not reachable from an entry point, and modules with too few dependents to count as shared

## History
- 2026-11-16 b15: created from knip
- 2026-11-16 b53: Sources line from dependency-cruiser
