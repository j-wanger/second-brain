---
name: Hide a tool output by flag, keeping the original for retrieval
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
When the model truncates or summarizes a tool output, only set a flag and optional model-written summary on the stored part; keep the original, substitute at render time, and let a retrieve tool clear the flag.

## Sources
- sources/repos/kenneth-ge__opencode-context-engineering.md: context-truncate.ts and message-v2.ts; unmeasured

## History
- 2026-11-18 b135: created from the opencode-context-engineering repo study; reversible removal for model-driven pruning
