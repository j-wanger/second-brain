---
name: Observe-only guardrail hooks, but a missing guardrail stops the tool
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Attach guardrail classifiers at fixed seams, such as ingest, the latest user message and tool input before execution, as observe-only hooks; if a configured guardrail module fails to load, the tool exits rather than run without it.

## Sources
- sources/repos/garrytan__gbrain.md: src/core/guardrails.ts and docs/guardrails.md

## History
- 2026-11-17 b126: created from the gbrain repo study
