---
name: Agents drove a structure score to its maximum on 300k lines of C
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Agents optimising a deterministic code-health score raised the average of about 300k lines of C from 5.6 to 10.0 in three part-time weeks for about $4,000 in tokens, through 2,903 commits and 54 PRs, behind a behaviour oracle.

## Sources
- notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md: vendor post; 10.0 is a score, not proven maintainability; playbook and harness not ablated; cost per model not given

## History
- 2026-11-16 b34: created from the CodeScene refactoring case
