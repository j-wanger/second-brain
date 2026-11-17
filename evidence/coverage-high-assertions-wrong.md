---
name: Generated tests reached most lines but asserted correctly far less often
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 210 LeetCode programs, strong models' generated tests reached about 86-98 percent line coverage, but only 31-56 percent of their assertions were correct, at most about 70 percent on any task.

## Sources
- notes/items/arxiv-org-abs-2406-04531.md: TESTEVAL Tables 1-4; a test with a wrong expected value still counted toward coverage; code-visible prompts, likely contaminated programs, 2024-era models
- notes/items/arxiv-org-abs-2406-04531.md: the note's conclusion: score generated tests by whether their assertions catch bugs, since a test that runs code but asserts nothing kills no mutant

## History
- 2026-11-17 b78: created from TESTEVAL
