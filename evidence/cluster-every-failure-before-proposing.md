---
name: Assign every failure to a cluster before proposing a change
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Before writing code, the optimizer writes failure clusters with a hypothesis and trace evidence; the host refuses the plan if any parent training failure is unassigned or the code already changed.

## Sources
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: loops/l6.py and l789.py; the note infers it blocks cherry-picking, not measured in isolation

- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: loops/l6.py: the plan refuses if active plugins already changed, and each cited message_index must be a real parent training message
## History
- 2026-11-16 b21: created from DSH harness evolution
- 2026-11-17 b95: Sources line from the dsh-harness-evolution repo study
