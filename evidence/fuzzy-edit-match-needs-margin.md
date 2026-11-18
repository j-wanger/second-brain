---
name: Use a fuzzy edit match only when it clearly beats the next place
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When an edit's old text matches nowhere exactly, try looser rules in turn; take a fuzzy match only if it is 97% alike or more and 8 points ahead of the next place, else show candidates 95% alike or more.

## Sources
- sources/repos/skeeto__prospero.md: src/edit.cpp replace format; runs of lines compared by edit distance; unmeasured

## History
- 2026-11-18 b156: created from the Prospero repo study
