---
name: Answering from a distilled wiki beat agentic search over raw documents
kind: finding
attached_to:
  - {to: precompute-before-the-question, as: evidence+}
---
Agentic search over raw documents took about 4x the tokens and cost per question, and scored roughly ten rubric points lower, than answering from the corpus distilled once into a wiki.

## Sources
- sources/repos/anthropics__claude-quickstarts.md: directional figures, not a benchmark; one ~2.7 MB corpus; question count, model and trials not stated; the README says about five times cheaper; the wiki build has a one-time cost

## History
- 2026-11-17 b113: created from the claude-quickstarts repository
