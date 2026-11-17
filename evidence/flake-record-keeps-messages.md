---
name: Keep each flake's failure message, not a count
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Each flake record keeps run leg, commit and failure message rather than a count, and the agent fixing the flake gets the test, its helpers and those recorded messages.

## Sources
- notes/items/arxiv-org-abs-2602-05465.md: proposed by the note, since causes often sit outside the test code; the authors' informal tries found adding helpers helped (unmeasured)
- notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: keep the run id and both attempts' logs of a same-commit red-then-green in the flake record before logs expire (the note's proposal)

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study
- 2026-11-16 f-b48: Sources line from the DeFlake note, moved from fix-the-flaky-head (verifier b48, log 7173)
