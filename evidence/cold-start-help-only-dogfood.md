---
name: A fresh agent learned a CLI from its help output alone
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
A fresh headless agent given one vague prompt and only the CLI's --help output found the registered store and created the change in six tool calls; a cold run with another vendor's agent also passed.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: one run per journey; the first run's model not stated, the second at medium reasoning in an isolated scratch world

## History
- 2026-11-17 b93: created from the OpenSpec repo study
