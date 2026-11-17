---
name: An instruction-file never-mock rule was broken in 2 of 5 agent mock commits
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In one repository whose CLAUDE.md says never mock except the LLM, the authors judged 2 of its 5 agent mock commits outside that exception; about 91% of CLAUDE.md files mention tests and about 12% mocks.

## Sources
- notes/items/arxiv-org-abs-2602-00409.md: Section 4.2, Table 12; a single example, compliance not checked elsewhere

## History
- 2026-11-17 b79: created from the over-mocking study
