---
name: Flag a guard hook that reads a field its host never sends
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Statically check guard hook scripts: flag one that reads tool arguments from the wrong input field and then exits 0 on the empty value, since it silently fails open and never blocks.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: tools/enforce/enforce-hooks.py hook verifier (.input instead of .tool_input)

## History
- 2026-11-17 b89: created from the Boucle repo note
