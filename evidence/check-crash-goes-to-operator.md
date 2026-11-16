---
name: A check's crash goes to the operator, not to the agent
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a check that sends work back crashes, times out or has an unknown exit, report it as a harness error to the operator; only a real check failure goes back to the agent, as the check's own short output.

## Sources
- notes/items/geminicli-com-docs-hooks-reference.md: proposed by the note's author after reading that a crashing hook's error text became the model's next prompt; unmeasured

## History
- 2026-11-16 b13: created from the Gemini CLI hooks reference
