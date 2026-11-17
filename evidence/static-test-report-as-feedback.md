---
name: Feed the test writer a static report while faults stay the grader
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After an agent writes tests, give it a deterministic static report naming weak assertions and missing edge inputs, such as truthiness-only checks or no empty-input case, while fault detection stays the real grader.

## Sources
- notes/items/arxiv-org-abs-2607-12068.md: the note's proposal; untested

## History
- 2026-11-17 b73: created from the agent-versus-human test quality paper
