---
name: Count a doc fetch as retrieval only if the page held content
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Score whether an agent obtained a document from the observation it got back, not the command it ran: after stripping navigation, the page must hold at least 1500 characters and 5 normative words.

## Sources
- sources/repos/dangtruong01__swe-cc-arxiv.md: compliance/core/retrieval.py; otherwise a run that never read the guidelines looks like one that read and ignored them

## History
- 2026-11-17 b121: created from the SWE-CC repo study
