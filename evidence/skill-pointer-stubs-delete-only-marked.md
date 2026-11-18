---
name: Generate skill pointer stubs and delete only the ones marked as generated
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep each skill once in a tracked tool-neutral directory; a script writes marker-tagged pointer stubs into each agent's skills directory and removes stale stubs only when they carry its marker, never a skill authored there directly.

## Sources
- sources/repos/strictdoc-project__strictdoc.md: developer/skills/install_skills.py, POINTER_MARKER (unmeasured)

## History
- 2026-11-18 b158: created; generate-host-adapters-from-neutral-source copies skills and checks drift in CI, this one writes pointers and guards deletion by marker
