---
name: Rewrite timestamps to a constant before injecting a log tail
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Before injecting a log tail into the prompt, rewrite its timestamps to a constant, so bytes that change on every fire do not break the provider's prefix cache mid-prompt.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: inject-plan.sh and the changelog; unmeasured

## History
- 2026-11-17 b101: created from the planning-with-files repo study
