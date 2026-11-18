---
name: Wrap an interactive debugger as a persistent agent tool
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Read the debugger's output up to its prompt, restart the session after each successful edit, restore breakpoints, and list the source around the current line after every command.

## Sources
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym pdb tool with auto_list

## History
- 2026-11-17 b74: created from debug-gym
