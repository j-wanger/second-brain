---
name: Validate each isolation probe against a control and a removed policy
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Judge every refusal an isolation probe sees against a control taken the same way that must reach the target, and require the probe suite to fail when the isolation policy is deleted. A probe that still passes is vacuous.

## Sources
- notes/items/gh-perplexityai-space.md: SPACE's network-isolation smoke test, with the operator namespace and in-sandbox DNS as controls; its docstring says it fails when default-deny is deleted

## History
- 2026-11-16 b23: created from SPACE
