---
name: "Parse a verdict strictly, retry a few times, then fail loudly"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Parse a model verdict strictly (last non-empty line, only the allowed answers); on an unparseable answer retry the judge a bounded number of times, then raise rather than guess.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: probe parser accepts only A or B; judge retries three times, then raises
- sources/repos/da-123-snake__Mutantion-Generation-Study.md: function.py retries a mutant-generation call up to 3 times, but its failure counter needs 5 failures, so exhausted retries are silently uncounted (the case to avoid)

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
- 2026-11-17 b121: Sources line from the mutant-generation study repo
