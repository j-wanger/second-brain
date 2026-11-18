---
name: Admit context by whole block and name what was left out
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
  - {to: tool-output-states-its-limits, as: technique}
---
Budget background context by whole block: protected blocks first, the rest spend what is left, and each omitted block is named in the prompt as a budget limit with how to read it, never slicing the joined prompt.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: context-management.md and learn.py (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
