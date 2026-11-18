---
name: "Number only the uncovered lines in the code excerpt"
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Prompt a test writer with a code excerpt kept to about 50 lines in which only the lines not yet executed carry their line numbers, plus a sentence naming which lines and branches do not run.

## Sources
- sources/repos/plasma-umass__coverup.md: segment.py tag_lines and the --line-limit default of 50; unmeasured in the repo

## History
- 2026-11-18 b149: created from the CoverUp repo study
