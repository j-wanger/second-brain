---
name: A check runs only if validated and pinned to its rule, and says unknown without evidence
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A rule check refuses to run unless it passed validation and review and is pinned to the rule's digest; when evidence is absent it returns unknown, never pass.

## Sources
- notes/items/gh-yujunzhou-tellonce.md: check_rule in lib/execution_support.py, an experiment API not wired to the stop hook

## History
- 2026-11-16 b47: created from the tellonce repository study
