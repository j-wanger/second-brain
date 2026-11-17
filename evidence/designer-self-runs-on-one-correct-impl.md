---
name: Let the test writer run on one correct implementation, grade on another
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Let a test writer run its tests against one correct implementation, so failures there flag false failures, while a second correct implementation stays hidden for grading so the check does not leak.

## Sources
- notes/items/arxiv-org-abs-2607-09123.md: the note's inference from ReProAgent's execution feedback (unmeasured)
- notes/items/kentcdodds-com-blog-testing-implementation-details.md: the note reads a test failing on a correct alternate implementation as coupled to one implementation's details

## History
- 2026-11-16 b56: created from ReProAgent
- 2026-11-17 b73: Sources line from the testing-implementation-details post
