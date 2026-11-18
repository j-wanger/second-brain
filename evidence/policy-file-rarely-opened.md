---
name: A rule file the agent must open itself was almost never opened
aliases: [pointer not followed]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A policy file the agent had to open itself was opened in 12 of 347 native runs (3.5%); 242 of 248 violations happened without it being opened.

## Sources
- notes/items/arxiv-org-abs-2607-26819.md: RepoComplianceBench, four coding agents on simple issues

## History
- 2026-11-16 b7: created from RepoComplianceBench
