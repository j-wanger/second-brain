---
name: Report which existing tests reach the changed code and whether the change updated them
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Link a test to a change statically: it counts as linked when it calls a production method the same change modified. After the change, report the linked existing tests and whether the change updated them.

## Sources
- notes/items/arxiv-org-abs-2610-35297.md: linking in 4.3.2 (Hamster static tool); the report is the paper's practical advice in 6.4

## History
- 2026-11-17 b75: created from the agent-versus-human testing PR study
