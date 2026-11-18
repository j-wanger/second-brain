---
name: Have a model draft guard predicates from tools and labelled examples
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Prompt a model with the agent type, its tool list, demonstration predicates and safe and unsafe examples, and have it write Python guard functions that return True on a violation, inspecting user input, tool output and intermediate steps.

## Sources
- sources/repos/haoyuwang99__AgentSpec.md: src/rules/llm/generate.py; the paper's over-blocking result is the finding model-drafted-predicates-over-block

## History
- 2026-11-17 b130: created from the AgentSpec repo study
