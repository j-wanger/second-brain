---
name: Send agent-to-agent prompts as one line, longer text as a file path
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Refuse a multi-line prompt to another agent's terminal, since its submission cannot be confirmed; join it into one line, or write the instructions to a workspace file and send the path.

## Sources
- sources/repos/Ark0N__Codeman.md: src/cli-agent.ts refusal message (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
