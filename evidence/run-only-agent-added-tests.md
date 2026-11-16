---
name: Run only the tests the agent added
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Grade only the test functions the agent added or changed, before and after the reference fix in separate runs of the same image, so the score isolates the agent's contribution from the existing suite.

## Sources
- notes/items/arxiv-org-abs-2412-02883.md: TDD-Bench Verified get_contributing_functions and modify_eval; found by splitting the diff text, which the note judges fragile

## History
- 2026-11-16 b25: created from TDD-Bench Verified
