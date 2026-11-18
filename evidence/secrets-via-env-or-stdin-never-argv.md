---
name: Send secrets to the sandbox by env channel or stdin, never argv
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Pass secrets into the agent's sandbox only through the environment channel or stdin, never on the command line, and forward guest environment variables under generated alias names so they cannot configure host tools.

## Sources
- sources/repos/trailofbits__coop.md: docs/trust-model.md and src/backend.rs, COOP_SSH_ENV_<index> aliases (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits coop repo study
