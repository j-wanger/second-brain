---
type: feature
name: "Every decision quotes its source"
project: second-brain
status: built
implemented_in: ["scripts/lint.py"]
governed_by:
  - {concept: quote-bound-judgment, status: met, how: "Lint fails a decision whose quote is not found verbatim in the note.", check: "scripts/lint.py"}
  - {concept: derived-knowledge-checkable-against-origin, status: partial, how: "Decisions trace to the note, and the note to a URL; the note itself is never checked against the original.", check: "scripts/lint.py"}
---
From batch b4, each new, refine, partial and attach decision carries a verbatim quote from its source note; code checks the quote is there.

## Gaps
- derived-knowledge-checkable-against-origin: Decisions trace to the note, and the note to a URL; the note itself is never checked against the original.

## History
- 2026-11-16 s2: created from the process audit
