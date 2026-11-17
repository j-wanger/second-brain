---
name: A hand-off file was accepted on its shape alone
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
One rollover harness accepted the agent's hand-off file on shape alone: rewritten, non-empty, under 24 KB, with at least 3 headings; its content was not checked, and a receipt was written whenever the shape passed.

## Sources
- notes/items/gh-2akouwu-reverify.md: read in code, not run; the note calls the check shallow

## History
- 2026-11-16 f-fix-b47: created (verifier fix-b47, log 7572): the structure-only acceptance stored as its own finding, apart from the technique stop-block-for-hand-off; evidence+ on check-the-scoring-instrument, since the acceptance check is an instrument nobody checked
