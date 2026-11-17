---
name: Discard a judge result with a failed call so the rerun retries it
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When any judge call for an item fails, discard that item's whole result rather than recording a zero, so the next incremental run retries it.

## Sources
- sources/repos/ALEX-nlp__OpenSkillEval.md: poster-eval README and report-eval judge; the same repo's report judge still scores a missing eval-agent report 0 and averages it in (the case to avoid)

## History
- 2026-11-17 b86: created from the OpenSkillEval repo note
