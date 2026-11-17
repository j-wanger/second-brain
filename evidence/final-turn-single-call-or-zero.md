---
name: The final turn must be one tool call with no trailing text
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
In RL on an agent's structured answer, check the decoded final turn: exactly one tool call and no trailing text; several or parallel calls, or extra text, give zero reward regardless of correctness.

## Sources
- sources/repos/OpenHands__codescout.md: reward code in the CodeScout training repo; unmeasured

## History
- 2026-11-17 b100: created from the CodeScout repo study
