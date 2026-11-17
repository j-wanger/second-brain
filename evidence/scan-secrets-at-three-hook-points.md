---
name: Scan for secrets at prompt, tool input and tool output
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Scan the user prompt and each tool's input before execution, where a block stops the leak, and each tool's output after execution, where a found secret is already in the model's context and should be considered compromised.

## Sources
- sources/repos/GitGuardian__ggshield.md: ggshield AI hook, hooks.py and models.py; unmeasured

## History
- 2026-11-17 b94: created from the ggshield AI-hook repo note
