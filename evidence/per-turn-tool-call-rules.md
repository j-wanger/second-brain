---
name: Deterministic per-turn tool-call rules as judges
kind: technique
attached_to:
  - {to: check-properties-over-the-trace, as: technique}
  - {to: deterministic-baseline-first, as: technique}
---
Prefer rule-based judges over agent judges, including per-turn trace checks that a given tool was or was not called in a given turn, beside output, exit-code and file checks.

## Sources
- notes/items/gh-alibaba-skill-up.md: internal/config/schema.go rule types tool_called_in_turn and tool_not_called_in_turn; agent_judge is marked expensive
- sources/repos/alibaba__skill-up.md: writing-evals guide prefers expect and rule-based checks, keeping agent judges for assertions that need semantic understanding

## History
- 2026-11-17 b81: created from Alibaba's skill-up
- 2026-11-17 b112: Sources line from the skill-up repo study
