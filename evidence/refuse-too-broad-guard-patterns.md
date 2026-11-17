---
name: Refuse guard patterns that match nothing specific
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Refuse a guard pattern that matches an empty command or every probe command, such as ls or git status, and warn when a pattern hits over half the calls it checks.

## Sources
- notes/items/gh-ryanalberts-best-of-agent-harnesses-tree-main-skills-rules-to-guards.md: _too_broad in scripts/rules.py; unmeasured

## History
- 2026-11-16 b47: created from the rules-to-guards study
