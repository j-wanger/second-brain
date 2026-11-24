---
name: Scan for secrets at prompt, tool input and tool output
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Scan the user prompt and each tool's input before execution, where a block stops the leak, and each tool's output after execution, withholding a found secret where the agent allows; otherwise it is already in the model's context and compromised.

## Sources
- sources/repos/GitGuardian__ggshield.md: ggshield AI hook, hooks.py and models.py; a later release withholds secret-bearing output on two agents instead of passing it with a warning (the case to avoid); unmeasured

## History
- 2026-11-17 b94: created from the ggshield AI-hook repo note
- 2026-11-23 b180: statement reworded and ggshield line extended: the repo later withholds secret-bearing output where the agent allows, rather than passing it with a warning (removal lens, note item 10)
