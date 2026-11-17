---
name: One agent ran tests six times against a prompt budget of one
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
Given a prompt budget of one test run, Claude Code made 6.1-6.4 test attempts per instance, while Codex mostly obeyed (about 1.2).

## Sources
- notes/items/arxiv-org-abs-2606-26978.md: To Run or Not to Run, RQ2 Quota-1; the quota prompt urged spending the budget ("Unused budget is wasted opportunity!"), a confound
- notes/items/arxiv-org-abs-2606-26978.md: quota modes were sometimes worse than barring tests outright (Codex Lite 68 vs 74), with the same confound

## History
- 2026-11-16 b51: created from To Run or Not to Run
