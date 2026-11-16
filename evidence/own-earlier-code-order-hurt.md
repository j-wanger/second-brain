---
name: Building in dependency order on its own earlier code hurt
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Filling stubbed files in random order passed 22%, against 17% in dependency order; the authors attribute the drop to the agent conditioning on its own wrong earlier code.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 ablation; the authors' attribution, not tested directly

## History
- 2026-11-16 b14: created from Commit0
