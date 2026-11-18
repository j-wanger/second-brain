---
name: Pass secrets by name into the child shell's environment
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Let the agent reference a secret only as $NAME; the harness puts the value into the child shell's environment, never the command text, and scrubs secret values from model-visible output, overflow files and outgoing messages.

## Sources
- sources/repos/letta-ai__letta-code.md: src/tools/secret-substitution.ts and overflow.ts; overflow files are scrubbed because they capture output before the model-facing scrub (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study
