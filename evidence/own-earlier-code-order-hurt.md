---
name: Building in dependency order on its own earlier code hurt
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
---
Filling stubbed files in random order passed 22%, against 17% in dependency order; the authors attribute the drop to the agent conditioning on its own wrong earlier code.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 ablation; the authors' attribution, not tested directly

## History
- 2026-11-16 b14: created from Commit0
- 2026-11-16 f-b14: moved from build-on-what-the-workspace-holds to the new idea own-unchecked-output-compounds (verifier b14: the b14 store_gap said no idea states this, so the outcome is new; build-on-what-the-workspace-holds is about pointing the agent at fixtures and helpers, which this finding does not test)
