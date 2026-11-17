---
name: Open-process agents' correct patches looked less like the developer's
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Among resolved patches with one backbone, an open-process repair agent's were clones of the developer patch 33.3% of the time with median edit distance 1467, against 53.5% and 344 for a fixed-workflow agent.

## Sources
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T4, Claude 3.5 Sonnet backbone; clone types from an LLM judge; confounded by agent design

## History
- 2026-11-17 b86: created from the study's supplementary repo; passing patches differ in shape by agent design
