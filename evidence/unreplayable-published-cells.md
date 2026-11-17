---
name: A published experiment's cells cannot be rerun from its repo
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Cells of a published context experiment read log files that the repo ignores and nothing regenerates, so a fresh clone gets no-such-file errors in those cells.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: verified: no logs folder in the template and *.log in .gitignore

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
