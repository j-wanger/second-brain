---
name: "Parse a verdict strictly, retry a few times, then fail loudly"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Parse a model verdict strictly (last non-empty line, only the allowed answers); on an unparseable answer retry the judge a bounded number of times, then raise rather than guess.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: probe parser accepts only A or B; judge retries three times, then raises

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
- 2026-11-17 b121: Sources line from the mutant-generation study repo
- 2026-11-17 f-b121: verifier b121 (log 16865): mutant-generation study Sources line removed; its loose parse that never raises contradicts this technique; moved to grader-surfaces-uncertainty as the case to avoid
