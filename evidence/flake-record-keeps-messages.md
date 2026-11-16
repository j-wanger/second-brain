---
name: Keep each flake's failure message, not a count
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Each flake record keeps run leg, commit and failure message rather than a count, and the agent fixing the flake gets the test, its helpers and those recorded messages.

## Sources
- notes/items/arxiv-org-abs-2602-05465.md: proposed by the note, since causes often sit outside the test code; the authors' informal tries found adding helpers helped (unmeasured)

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study
