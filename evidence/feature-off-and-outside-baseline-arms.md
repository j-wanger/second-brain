---
name: Compare feature on, feature tools removed, and an outside plain harness
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run three arms: the feature on; the same harness with only the feature's tools removed; and a different harness built on plain tools (search, read, shell) as an outside baseline.

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: SC-ON, SC-OFF and OpenCode, section 4.1
- notes/items/gh-swe-agent-mini-swe-agent.md: the note proposes this minimal agent (one bash tool, linear history) with the pinned model as an outside control arm; inferred, not run

## History
- 2026-11-16 b17: created from Code Isn't Memory
- 2026-11-16 b23: Sources line from mini-swe-agent; statement unchanged
