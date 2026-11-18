---
name: Merge findings from text only, boosting confidence per distinct process
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
The synthesizer merges reviewers' findings from their text alone, opening no files and dropping nothing. A merged finding's confidence is min(99, highest + 10 per extra distinct process); low confidence goes to verification, not suppression.

## Sources
- sources/repos/umputun__revmux.md: app/prompt/defaults/prompts/synthesis.md; one process reporting under two lenses is one source; read, not run

## History
- 2026-11-18 b161: created from the revmux repo note
