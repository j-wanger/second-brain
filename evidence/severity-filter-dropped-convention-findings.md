---
name: A severity filter dropped every convention finding the finder made
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Given a repository's CLAUDE.md, a review finder reported 20 and 21 of 25 convention violations in two runs but posted 0 of 25: it rated them low, and the default medium severity filter dropped them.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/repo-instructions; one model, 2 runs; other models posted between 2 and 6 of 25

## History
- 2026-11-18 b136: created from the kodus-ai repo study
