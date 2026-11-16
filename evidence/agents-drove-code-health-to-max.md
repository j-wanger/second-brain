---
name: Agents drove a structure score to its maximum on 300k lines of C
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence+}
---
Agents optimising a deterministic code-health score raised the average of about 300k lines of C from 5.6 to 10.0 in three part-time weeks for about $4,000 in tokens, through 2,903 commits and 54 PRs, behind a behaviour oracle.

## Sources
- notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md: vendor post; 10.0 is a score, not proven maintainability; playbook and harness not ablated; cost per model not given

## History
- 2026-11-16 b34: created from the CodeScene refactoring case
- 2026-11-16 f-b34: moved from passing-code-still-erodes to keep-detectors-out-of-the-objective (verifier b34, log 4597): it shows a structure score made the objective driven to its maximum with maintainability unproven, nothing about passing code eroding
